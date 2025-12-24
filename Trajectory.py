import numpy as np
from random import randint


class PointState:
    def __init__(self, theta: float, radius: float, 
                 x: float, y: float):
        self.theta = np.array(theta)
        self.radius = np.array(radius)
        self.x = np.array(x)
        self.y = np.array(y)

    def toNdArray(self):
        return np.array([self.theta, self.radius, self.x, self.y])

    def fromNdArray(arr: np.ndarray):
        return PointState(arr[0], arr[1], arr[2], arr[3])


class Planet:

    def __init__(self, t0: float, tf: float, h: float):
        self.times = list()
        self.states = list()
        self.t0, self.tf, self.h = t0, tf, h
        self.OMEGA, self.THETA_0, self.RADIUS_0, self.A = Planet.get_starting_values()
    

    # state derivative function
    def _sdf(self, t: float, array):
        resDer = np.zeros(4)
        theta = self.THETA_0 + self.OMEGA*t
        resDer[0] = self.OMEGA
        resDer[1] = 2 * self.A * self.OMEGA * np.sin(theta)
        resDer[2] = 2*self.A*self.OMEGA*np.sin(theta)*(1-2*np.cos(theta))
        resDer[3] = 2*self.A*self.OMEGA*(np.cos(theta)-np.cos(2*theta))
        return resDer


    def simulate_orbit(self):
        times = []
        states = []
        theta_init = self.THETA_0
        radius_init = self.RADIUS_0
        x_init = radius_init * np.cos(theta_init)
        y_init = radius_init * np.sin(theta_init)
        state = PointState(theta_init, radius_init, x_init, y_init)
        t = self.t0
        while t < self.tf:
            times.append(t)
            states.append(state.toNdArray())
            t, y_next = self._rk4_step(self._sdf, t, state.toNdArray(), self.h)
            state = PointState(y_next[0], y_next[1], y_next[2], y_next[3])
        
        self.times = np.array(times)
        self.states = np.array(states)


    @staticmethod
    def _rk4_step(f, t, y, h):
        k1 = f(t, y)
        k2 = f(t + 0.5*h, y + 0.5*h*k1)
        k3 = f(t + 0.5*h, y + 0.5*h*k2)
        k4 = f(t + h, y + h*k3)
        y_next = y + (h/6.0)*(k1 + 2*k2 + 2*k3 + k4)
        return t + h, y_next


    @staticmethod
    def get_starting_values():
        omega = 5 / randint(4, 12)
        theta_0 = 1
        radius_0 = randint(1, 15)
        a = radius_0 / (1 - np.cos(theta_0)) / 2
        return omega, theta_0, radius_0, a
