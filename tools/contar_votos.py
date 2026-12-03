#!/usr/bin/env python3
"""Cuenta los votos A/B en los comentarios del último Short del canal.

Uso:
  YOUTUBE_API_KEY=... python3 tools/contar_votos.py              # último video del canal
  YOUTUBE_API_KEY=... python3 tools/contar_votos.py --video ID   # un video concreto

Reglas del conteo:
- Un voto por persona (cuenta su comentario más reciente que tenga A o B).
- El voto va al inicio del comentario: "A", "la A", "opción B", "B!!",
  "voto por la a", "B que vuelva la abuela". "a ver..." no cuenta.
- No cuenta los comentarios del propio canal.

Imprime una línea JSON: {"video": ..., "titulo": ..., "A": n, "B": n,
"ganador": "A" | "B" | null, "comentarios": n}. ganador es null si no hay votos
o si hay empate.
"""
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = "https://www.googleapis.com/youtube/v3/"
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video")
    ap.add_argument("--handle", default=HANDLE)
    args = ap.parse_args()
    if not os.environ.get("YOUTUBE_API_KEY"):
        print(json.dumps({"error": "falta YOUTUBE_API_KEY"}))
        sys.exit(2)

    canal_id, uploads = canal(args.handle)
    video, titulo = (args.video, "") if args.video else ultimo_video(uploads)

    por_autor = {}
    total = 0
    token = None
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

    a = sum(1 for v in por_autor.values() if v == "A")
    b = sum(1 for v in por_autor.values() if v == "B")
    ganador = "A" if a > b else "B" if b > a else None
    print(json.dumps({"video": video, "titulo": titulo, "A": a, "B": b, "ganador": ganador, "comentarios": total}, ensure_ascii=False))


if __name__ == "__main__":
    main()
