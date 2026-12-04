"""Música con instrumentos reales: eventos -> audio estéreo con soundfont (tinysoundfont)."""
import numpy as np
import tinysoundfont as tsf

SF2 = "/home/claude/mrbumpy409/generaluser-gs/GeneralUser-GS.sf2"
SR = 44100
# canal -> (banco, programa GM)
PROG = {"piano": (0, 0), "marimba": (0, 12), "guitar": (0, 24), "steel": (0, 25), "strings": (0, 48),
        "pizz": (0, 45), "flute": (0, 73), "harp": (0, 46), "bass": (0, 33), "celesta": (0, 8),
        "ocarina": (0, 79), "cello": (0, 42), "violin": (0, 40), "pad": (0, 89), "bell": (0, 14), "drums": (128, 0)}
# el canal 9 (índice 10 al saltarlo) es la batería en General MIDI
CH = {}
_k = 0
for n in PROG:
    if n == "drums":
        CH[n] = 9
        continue
    if _k == 9:
        _k += 1
    CH[n] = _k
    _k += 1


def render(events, dur, gains=None):
    """events: lista de (instrumento, t0, largo, nota_midi, velocidad 1-127). Devuelve array (N,2) float."""
    s = tsf.Synth(samplerate=SR, gain=0)
    sf = s.sfload(SF2)
    for name, (bank, prog) in PROG.items():
        s.program_select(CH[name], sf, bank, prog)
    ev = []
    for inst, t0, ln, note, vel in events:
        ev.append((t0, 1, CH[inst], note, vel))
        ev.append((t0 + ln, 0, CH[inst], note, 0))
    ev.sort(key=lambda e: (e[0], e[1]))
    N = int(dur * SR)
    out = np.zeros((N, 2), np.float32)
    pos = 0
    for t, kind, ch, note, vel in ev + [(dur, 2, 0, 0, 0)]:
        i = min(N, int(t * SR))
        if i > pos:
            blk = np.frombuffer(s.generate(i - pos), dtype=np.float32).reshape(-1, 2)
            out[pos:pos + len(blk)] = blk[: N - pos]
            pos = i
        if kind == 1:
            s.noteon(ch, note, vel)
        elif kind == 0:
            s.noteoff(ch, note)
    return out
