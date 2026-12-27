#!/usr/bin/env python3
"""Read a machine's saved positions, check them, and place its parts at any moment between them.

Input: one JSON file per position of the main shaft, in order, each holding
  {"bodies": [{"id": "main.asm#cam_a", "matrix": [16 numbers, column by column]}, ...]}
which is what the 3D Builds command-line tool writes with --pose ... --built FILE.json.
Save one full cycle, both ends included (0 to 360 degrees).

  python3 poses.py poses/*.json      which parts move, which never do, which hop or don't come back

From Python:
  from poses import load, pivots, place
  K = load(files); C = pivots(K); M = place(K, C, 'cam_a', 0.37)     # 4x4 matrix, 37% round the cycle

Why it exists: between two saved positions a part has to turn about ITS OWN axis. If you blend the
matrices, or turn the part about the drawing's origin, fast parts swerve off their shafts and back
between every pair of positions, though every saved position is right.
Needs: pip install numpy
"""
import json, math, sys
import numpy as np

def load(files):
    K = []
    for f in files:
        d = json.load(open(f)); K.append({b['id'].split('#')[-1]: np.array(b['matrix'], float).reshape(4, 4).T for b in d['bodies']})
    return K

def turn(A, B):
    """angle (radians) and axis of the turn that takes A to B, in A's own axes"""
    R = A[:3, :3].T @ B[:3, :3]; w = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / 2; s = np.linalg.norm(w); c = (np.trace(R) - 1) / 2
    return math.atan2(s, c), (w / s if s > 1e-9 else np.array([0, 0, 1.]))

def pivots(K, centers=None):
    """the point each part turns about, in its own coordinates, worked out from its saved positions.
    A part on a fixed shaft has one point that never moves. A part that spins while it slides or swings
    (a grinding wheel on a moving arm) has none, so take the point whose path is smoothest.
    centers: optional {part: middle of its shape}, the first guess for parts that hardly turn"""
    out = {}
    for b in K[0]:
        c0 = np.array((centers or {}).get(b, (0, 0, 0)), float); c = c0
        R = np.array([k[b][:3, :3] for k in K]); p = np.array([k[b][:3, 3] for k in K])
        an = np.array([turn(x[b], y[b])[0] for x, y in zip(K, K[1:])]); on = an > math.radians(1)
        solve = lambda L, r: np.linalg.lstsq(np.r_[L.reshape(-1, 3), np.eye(3) * 1e-4], np.r_[r.reshape(-1), c0 * 1e-4], rcond=None)[0]
        if on.sum() >= 4:
            L, r = (R[:-1] - R[1:])[on], (p[1:] - p[:-1])[on]; x = solve(L, r)
            if np.abs(L @ x - r).max() < .02: c = x
            else:
                near = on[:-1] | on[1:]; L = (R[:-2] - 2 * R[1:-1] + R[2:])[near]; r = -(p[:-2] - 2 * p[1:-1] + p[2:])[near]; w = np.ones(len(r))
                for _ in range(12):                                          # ease off the few moments when the arm itself jerks
                    x = solve(L * w[:, None, None], r * w[:, None]); w = 1 / np.sqrt(np.linalg.norm(L @ x - r, axis=1) + 1e-3)
                c = x
        out[b] = c
    return out

def between(A, B, t, c):
    """placement a fraction t of the way from A to B, turning about the part's own point c"""
    a, w = turn(A, B); a *= t; X = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])
    M = np.eye(4); M[:3, :3] = A[:3, :3] @ (np.eye(3) + math.sin(a) * X + (1 - math.cos(a)) * X @ X)
    p = (A[:3, :3] @ c + A[:3, 3]) * (1 - t) + (B[:3, :3] @ c + B[:3, 3]) * t; M[:3, 3] = p - M[:3, :3] @ c; return M

def place(K, C, part, phase):
    """placement of a part at phase 0..1 of the cycle"""
    n = len(K) - 1; f = min(max(phase, 0), 1) * n; k = min(n - 1, int(f)); return between(K[k][part], K[k + 1][part], f - k, C[part])

def main(files):
    if len(files) < 3: sys.exit(__doc__)
    K = load(files); C = pivots(K); still = []; back = []; fast = []; hop = []
    for b in K[0]:
        P = np.array([k[b][:3, :3] @ C[b] + k[b][:3, 3] for k in K]); st = np.linalg.norm(np.diff(P, axis=0), axis=1); an = np.array([math.degrees(turn(x[b], y[b])[0]) for x, y in zip(K, K[1:])])
        if st.max() < 1e-3 and an.max() < .01: still.append(b); continue
        if an.max() > 90: fast.append(f'{b} ({an.max():.0f} degrees)')
        m = np.sort(st)
        if m[-1] > .5 and m[-1] > 6 * max(m[-3], .05): hop.append(f'{b} (step {int(st.argmax())}, {m[-1]:.1f})')
        if np.linalg.norm(P[-1] - P[0]) > .05 or math.degrees(turn(K[0][b], K[-1][b])[0]) > .5: back.append(b)
    line = lambda s, L: print(f'{s} ({len(L)}):', ', '.join(L) or 'none')
    print(f'{len(K)} positions, {len(K[0])} parts, {len(K[0]) - len(still)} of them moving')
    line('Never move', still); line('End somewhere else than they began. Right for a table that steps or a wheel geared at an odd ratio, wrong for a lever', back)
    line('Turn more than 90 degrees between two positions, so the direction is unsafe: save more positions', fast); line('Hop at one step', hop)
    if len(still) == len(K[0]): print('NOTHING MOVES. The export ignored the crank. Do not film this.')
if __name__ == '__main__': main(sys.argv[1:])
