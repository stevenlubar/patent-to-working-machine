#!/usr/bin/env python3
"""Find stretches of a video that are frozen, and single frames that jump.

  python3 check_video.py film.mp4                      whole film
  python3 check_video.py film.mp4 --from 72 --to 117   one scene, in seconds
  python3 check_video.py film.mp4 --strip 81.5         also save 12 consecutive frames from 81.5 s

A machine shot should have no frozen stretch. A jump is a frame that differs from the one
before it far more than its neighbors do: a cut, or a part that hopped. Look at every one.
Needs: pip install opencv-python-headless numpy
"""
import argparse, sys
import cv2, numpy as np

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('video'); a.add_argument('--from', dest='t0', type=float, default=0); a.add_argument('--to', dest='t1', type=float, default=1e9)
    a.add_argument('--strip', type=float); a.add_argument('--out', default='strip.jpg'); a.add_argument('--still', type=float, default=.5, help='report frozen stretches at least this many seconds long')
    o = a.parse_args(); c = cv2.VideoCapture(o.video); fps = c.get(cv2.CAP_PROP_FPS)
    if not c.isOpened() or not fps: sys.exit('Cannot open ' + o.video)
    n = 0; prev = None; T = []; D = []; strip = []
    while True:
        ok, f = c.read()
        if not ok: break
        t = n / fps; n += 1
        if o.strip is not None and t >= o.strip - 1e-6 and len(strip) < 12: strip.append(cv2.resize(f, (640, round(640 * f.shape[0] / f.shape[1])), interpolation=cv2.INTER_AREA))
        if t < o.t0 or t > o.t1: prev = None; continue
        g = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA).astype(np.int16)
        if prev is not None: T.append(t); D.append(float(np.abs(g - prev).mean()))
        prev = g
    D = np.array(D); still = D < .02; i = 0; frozen = []
    while i < len(D):
        if still[i]:
            j = i
            while j < len(D) and still[j]: j += 1
            if (j - i) / fps >= o.still: frozen.append((T[i], T[j - 1]))
            i = j
        else: i += 1
    jumps = []
    for i in range(len(D)):
        near = np.r_[D[max(0, i - 4):i], D[i + 1:i + 5]]
        if len(near) and D[i] > 1 and D[i] > 3 * max(np.median(near), .3): jumps.append((T[i], D[i]))
    print(f'{len(D) + 1} frames checked at {fps:g} a second')
    print('Frozen:', ', '.join(f'{a:.1f}-{b:.1f} s' for a, b in frozen) or 'none')
    print('Jumps (cuts, or parts that hop):', ', '.join(f'{t:.2f} s' for t, _ in jumps) or 'none')
    if strip:
        while len(strip) % 4: strip.append(strip[0] * 0)
        cv2.imwrite(o.out, cv2.vconcat([cv2.hconcat(strip[i:i + 4]) for i in range(0, len(strip), 4)])); print('Saved', o.out)
if __name__ == '__main__': main()
