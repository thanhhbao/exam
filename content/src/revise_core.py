"""Placement-exam revision layer: Level (1/2) + knowledge-group labels for every MCQ slot,
helpers to author new questions. Level/group live only here (never in the exam JSON)."""
from lib import mcq

LV_NAME = {1: 'nhận biết', 2: 'hiểu'}

def N(id, q, ok, bad, why, lvl, grp, topic=''):
    """bad: 3 wrong options; each is a str or (str, reason-it-is-wrong)."""
    wrong = [(b, '') if isinstance(b, str) else b for b in bad]
    d = mcq(id, q, ok, wrong, why, LV_NAME[lvl], topic or grp)
    d['lvl'], d['grp'] = lvl, grp
    return d

# ---- Level / group per slot --------------------------------------------------------
# M3 groups: F=AI fundamentals, M=traditional ML, N=neural net & activation, L=loss/optimization/training,
#            E=metrics & generalization, A=architectures (+CV/NLP), G=LLM & transfer learning, P=AI products.
# Token = <group><level>, in slot order 01..43.
M3 = {
1: "F1 F2 M1 G1 M1 N1 N1 A1 L2 L1 E2 E1 A2 A2 G2 P1 G2 F1 N1 L1 L1 L1 E1 A2 G1 M2 M2 M1 E1 F1 N2 E2 L1 M2 M1 A1 A1 N2 L2 N1 A1 L2 P2",
2: "F2 F1 F1 F1 M2 L2 N2 N1 L2 L1 E2 E1 A1 A2 G2 P2 M1 N1 N2 L1 L1 E2 P1 A2 G2 M2 N1 L1 L2 L1 M1 E1 G1 M1 M2 M1 A2 A1 G1 N1 E1 A1 A1",
3: "F1 F2 F1 F1 M2 N1 N1 G1 L1 L1 E2 E2 A2 A1 G2 P2 M1 N2 N2 L2 L2 L1 E1 A1 G2 M2 G1 E1 P1 N1 M1 L1 A2 M1 M1 M2 L1 A1 A2 A1 N1 E1 L2",
4: "M1 F1 M2 M2 M1 L1 F1 N1 E2 L2 E2 E1 A2 G1 G1 P2 M1 N1 N2 N1 L2 L1 E1 A2 G2 F2 F1 A1 G2 N2 M2 L1 A1 M1 A2 A1 P1 L2 L1 L1 N1 A1 E1",
}
# M1 / M4 / coding levels:  slot-number -> level
M1L = {
1: {1:1,2:1,3:2,4:2,5:1,7:1,8:1,9:2,10:1,11:2,12:1,13:2},
2: {1:1,2:1,3:2,4:2,6:1,7:1,8:2,9:1,10:2,11:1,12:1,13:2},
3: {1:1,2:1,3:2,4:1,6:1,7:1,8:2,9:2,10:2,11:1,12:1,14:2},
4: {1:1,2:1,3:2,4:1,5:1,7:1,8:2,9:2,10:2,11:1,12:1,14:2},
}
M4L = {  # slot -> level (v2 scenario slots kept = level 2, replaced short items = level 1)
1: {1:2,2:1,3:1,4:2,5:1,6:2,7:1,8:2,9:1,10:1},
2: {1:1,2:2,3:1,4:1,5:2,6:2,7:1,8:2,9:1,10:1},
3: {1:2,2:1,3:2,4:1,5:1,6:2,7:2,8:1,9:1,10:1},
4: {1:2,2:1,3:1,4:2,5:1,6:2,7:1,8:2,9:1,10:1},
}
CODEL = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2}  # m2-01..05
GROUP_TARGET = {'F': (3, 1), 'M': (4, 3), 'N': (4, 2), 'L': (5, 3), 'E': (3, 2), 'A': (4, 3), 'G': (2, 2), 'P': (1, 1)}

def m3_labels(n):
    toks = M3[n].split()
    assert len(toks) == 43, (n, len(toks))
    return {f'e{n}-m3-{i:02d}': (t[0], int(t[1])) for i, t in enumerate(toks, 1)}
