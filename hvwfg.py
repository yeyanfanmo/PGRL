import numpy as np
from pymoo.indicators.hv import HV

def wfg(points, ref_point):
    pts = np.asarray(points, dtype=float)
    ref = np.asarray(ref_point, dtype=float)
    if pts.size == 0:
        return 0.0
    if pts.ndim == 1:
        pts = pts.reshape(1, -1)
    return float(HV(ref_point=ref)(pts))
