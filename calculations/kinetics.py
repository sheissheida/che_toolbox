import numpy as np
from scipy.integrate import odeint


def batch_reactor(concentrations: list, t: float, k: float) -> list:
    Ca = concentrations[0]
    Cb = concentrations[1]

    dCa_dt = (-k) * Ca
    dCb_dt = k * Ca

    return [dCa_dt, dCb_dt]


def solve_reactor_kinetics(k: float, time_max: float):
    C0 = [1.0, 0.0]

    t = np.linspace(0, time_max, 100)

    solution = odeint(batch_reactor, C0, t, args=(k,))

    return t, solution 

