"""Interpolasi dan regresi untuk kurva y = g(Q)."""
import numpy as np
from scipy.interpolate import CubicSpline


def linear(Qn, yn, Q):
    return np.interp(Q, Qn, yn)
