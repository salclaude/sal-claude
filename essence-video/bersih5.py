"""Footage tambahan (video 5, untuk hook 2): flip, buang tanda TikTok, cantikkan. Guna: python3 bersih5.py <video5> <video2> <folder_kerja>"""
import sys
A = sys.argv[1:4]; sys.argv = ["bersih.py", A[0], A[1], A[2]]
from bersih import *
LUT = np.clip((np.arange(256) / 255) ** .84 * 255, 0, 255).astype(np.uint8)
def one5(a):  # muka agak gelap dalam klip ini: cerahkan dulu sebelum beauty()
    return beauty(cv2.LUT(cv2.inpaint(a[0], a[1], 4, cv2.INPAINT_TELEA), LUT))[:, ::-1]
if __name__ == "__main__":
    cv2.setNumThreads(1); F = read(A[0])[:440]; G = read(A[1])
    ml = box_mask(G[3:85], (3, 380, 100, 464), 120); mr = box_mask(G[106:], (376, 636, 464, 716), 120)
    # kedudukan tanda klip ini: cari anjakan terbaik, kemudian campur glif sebenar klip ini
    mn = F[115:, 600:740, 340:].min(0).max(2).astype(float); g = (G[106:, 600:740, 340:].min(0).max(2) > 120).astype(float)
    sc = {(dy, dx): (np.roll(g, (dy, dx), (0, 1)) * (mn - mn.mean())).sum() for dy in range(-20, 21) for dx in range(-24, 25)}
    dy, dx = max(sc, key=sc.get); print("anjakan", dy, dx)
    mr = cv2.dilate(np.roll(mr, (dy, dx), (0, 1)), np.ones((3, 3), np.uint8))
    own = np.zeros_like(mr); own[620:730, 350:] = (F[115:, 620:730, 350:].min(0).max(2) > 150) * 255
    mr = cv2.bitwise_or(mr, cv2.dilate(own, np.ones((7, 7), np.uint8)))
    J = [(f, ml if i < 94 else cv2.bitwise_or(ml, mr) if i < 110 else mr) for i, f in enumerate(F)]
    with ProcessPoolExecutor(4) as ex: write(list(ex.map(one5, J, chunksize=16)), f"{A[2]}/c5.mp4")
