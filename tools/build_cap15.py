"""Cap 15: escenas LIMPIAS (sin texto); los gráficos van en HyperFrames."""
import json
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b

b.FR = "/home/claude/matias_video15/frames"
b.TMP = "/home/claude/matias_video15/tmp"
b.OUT = "/home/claude/matias_video15"
TMP = b.TMP
scene = b.scene
N_SC = 5


def build(which):
    TL = json.load(open(f"{TMP}/timeline.json"))
    D = {i: TL["scenes"][str(i)]["dur"] for i in range(1, N_SC + 1)}
    S = {1: partial(scene, 1, D[1], (1.0, 1.25), (0.5, 0.5), (0.55, 0.6), []),
         2: partial(scene, 2, D[2], (1.0, 1.3), (0.5, 0.5), (0.65, 0.7), []),
         3: partial(scene, 3, D[3], (1.0, 1.3), (0.5, 0.5), (0.65, 0.7), []),
         4: partial(scene, 4, D[4], (1.0, 1.3), (0.5, 0.5), (0.65, 0.7), []),
         5: partial(scene, 5, D[5], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [])}
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or list(range(1, N_SC + 1)))
