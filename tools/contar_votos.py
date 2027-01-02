#!/usr/bin/env python3
"""Cuenta los votos A/B de la serie en los comentarios de YouTube e Instagram.

Uso:
  python3 tools/contar_votos.py                      # último video de cada red
  python3 tools/contar_votos.py --video ID           # un video concreto de YouTube
  python3 tools/contar_votos.py --ig-media ID        # una publicación concreta de Instagram

Credenciales (variables de entorno; una red sin su credencial se omite):
- YOUTUBE_API_KEY: clave de la YouTube Data API v3 (solo lectura de datos públicos).
- INSTAGRAM_TOKEN: token de larga duración de la API de Instagram con inicio de
  sesión de Instagram, con permiso instagram_business_manage_comments. Dura 60 días.

TikTok no se cuenta: su API no deja leer comentarios a creadores (solo la Research
API, reservada a investigadores).

Reglas del conteo:
- Un voto por persona y red (su comentario más reciente que tenga A o B).
- El voto va al inicio del comentario: "A", "la A", "opción B", "B!!",
  "voto por la a", "B que vuelva la abuela". "a ver..." no cuenta.
- No cuenta los comentarios de la propia cuenta.

Imprime una línea JSON con los votos por red, el total y "ganador"
("A" | "B" | null si no hay votos o hay empate). "omitidas" lista las redes que
no se pudieron contar y por qué.
"""
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.error
import urllib.request

API = "https://www.googleapis.com/youtube/v3/"
IG_API = "https://graph.instagram.com/v23.0/"
HANDLE = "@Matias.Tudecides"

# El voto va al inicio del comentario: "A", "la B", "opción A", "voto por la b", "B!!! que vuelva la abuela".
VOTO = re.compile(
    r"^\W*(?:yo\s+)?(?:voto\s+(?:por\s+)?)?(?:la\s+)?(?:opci[oó]n\s+)?([ab])(?![a-záéíóúñ])",
    re.IGNORECASE,
)


def get(endpoint, **params):
    params["key"] = os.environ["YOUTUBE_API_KEY"]
    url = API + endpoint + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def canal(handle):
    data = get("channels", part="id,contentDetails", forHandle=handle)
    item = data["items"][0]
    return item["id"], item["contentDetails"]["relatedPlaylists"]["uploads"]


def ultimo_video(uploads):
    data = get("playlistItems", part="snippet,contentDetails", playlistId=uploads, maxResults=5)
    items = sorted(
        data["items"],
        key=lambda i: i["contentDetails"].get("videoPublishedAt", ""),
        reverse=True,
    )
    s = items[0]
    return s["contentDetails"]["videoId"], s["snippet"]["title"]


def voto(texto):
    m = VOTO.match(texto.strip())
    if not m:
        return None
    # "a ver...", "a mí me gusta": una "a" seguida de texto en minúscula es preposición, no voto.
    resto = texto.strip()[m.end():]
    if m.group(1) == "a" and re.match(r"\s+[a-záéíóúñ]", resto) and not re.match(r"\W*(?:opci|la\s)", texto.strip(), re.I):
        return None
    return m.group(1).upper()


def votos_youtube(video=None, handle=HANDLE):
    canal_id, uploads = canal(handle)
    titulo = ""
    if not video:
        video, titulo = ultimo_video(uploads)
    por_autor, total, token = {}, 0, None
    while True:
        params = dict(part="snippet", videoId=video, maxResults=100, order="time", textFormat="plainText")
        if token:
            params["pageToken"] = token
        data = get("commentThreads", **params)
        for it in data.get("items", []):
            c = it["snippet"]["topLevelComment"]["snippet"]
            total += 1
            autor = c.get("authorChannelId", {}).get("value", c.get("authorDisplayName"))
            if autor == canal_id:
                continue
            v = voto(c.get("textOriginal", ""))
            if v and autor not in por_autor:  # order=time: el primero que vemos es el más reciente
                por_autor[autor] = v
        token = data.get("nextPageToken")
        if not token:
            break
    return {"id": video, "titulo": titulo, "comentarios": total, "por_autor": por_autor}


def ig_get(path, **params):
    params["access_token"] = os.environ["INSTAGRAM_TOKEN"]
    url = path if path.startswith("http") else IG_API + path + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def votos_instagram(media=None):
    yo = ig_get("me", fields="username")["username"]
    caption = ""
    if not media:
        data = ig_get("me/media", fields="id,caption,timestamp,media_product_type", limit=10)
        items = [m for m in data.get("data", []) if m.get("media_product_type") == "REELS"] or data.get("data", [])
        items.sort(key=lambda m: m.get("timestamp", ""), reverse=True)
        media, caption = items[0]["id"], (items[0].get("caption") or "").split("\n")[0]
    comentarios = []
    data = ig_get(f"{media}/comments", fields="text,username,timestamp", limit=50)
    while True:
        comentarios += data.get("data", [])
        nxt = data.get("paging", {}).get("next")
        if not nxt:
            break
        data = ig_get(nxt)
    comentarios.sort(key=lambda c: c.get("timestamp", ""), reverse=True)
    por_autor = {}
    for c in comentarios:
        autor = c.get("username")
        if autor == yo:
            continue
        v = voto(c.get("text", ""))
        if v and autor not in por_autor:
            por_autor[autor] = v
    return {"id": media, "titulo": caption, "comentarios": len(comentarios), "por_autor": por_autor}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video")
    ap.add_argument("--ig-media")
    ap.add_argument("--handle", default=HANDLE)
    args = ap.parse_args()

    redes = {
        "youtube": ("YOUTUBE_API_KEY", lambda: votos_youtube(args.video, args.handle)),
        "instagram": ("INSTAGRAM_TOKEN", lambda: votos_instagram(args.ig_media)),
    }
    salida = {"redes": {}, "omitidas": {"tiktok": "su API no deja leer comentarios"}}
    a = b = 0
    for nombre, (var, contar) in redes.items():
        if not os.environ.get(var):
            salida["omitidas"][nombre] = f"falta {var}"
            continue
        try:
            r = contar()
        except (urllib.error.URLError, KeyError, IndexError, ValueError) as e:
            detalle = e.read().decode()[:300] if isinstance(e, urllib.error.HTTPError) else str(e)
            salida["omitidas"][nombre] = f"error: {detalle}"
            continue
        ra = sum(1 for v in r["por_autor"].values() if v == "A")
        rb = sum(1 for v in r["por_autor"].values() if v == "B")
        salida["redes"][nombre] = {"id": r["id"], "titulo": r["titulo"], "comentarios": r["comentarios"], "A": ra, "B": rb}
        a, b = a + ra, b + rb
    salida.update({"A": a, "B": b, "ganador": "A" if a > b else "B" if b > a else None})
    print(json.dumps(salida, ensure_ascii=False))
    if not salida["redes"]:
        sys.exit(2)


if __name__ == "__main__":
    main()
