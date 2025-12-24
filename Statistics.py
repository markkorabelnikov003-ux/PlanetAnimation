import numpy as np

class Statistics:
    def __init__(self, planet):
        self.times = list(map(lambda i: round(i, 2), planet.times))
        self.theta, self.r, self.x, self.y = planet.states[:, 0], planet.states[:, 1], planet.states[:, 2], planet.states[:, 3]

    def get_speed(self):
        x = self.x
        y = self.y
        t = self.times
        h2 = t[2] - t[0]
        v = []
        for i in range(1, len(t)-1):
            v.append((((x[i+1] - x[i-1]) / h2) ** 2 + ((y[i+1] - y[i-1]) / h2) ** 2) ** 0.5)
        v_avg = sum(v) / len(v)
        tv_max = [t[v.index(max(v))], max(v)]
        tv_ready = [['t', 'v']]
        for i in range(len(t) - 2):
            tv_ready.append([t[i], v[i]])
        return [[t[1:-1], v], v_avg, tv_max, tv_ready]
    
    def get_angle_speed(self):
        theta = self.theta
        t = self.times
        theta_dif = []
        for i in range(len(t)):
            theta_dif.append((theta[2] - theta[1]) / (t[2] - t[1]))
        theta_dif_ready = [['t', 'v']]
        for i in range(len(t)):
            theta_dif_ready.append([t[i], theta_dif[i]])
        return [[t, theta_dif], theta_dif_ready]

    def get_curvature(self):
        x = self.x
        y = self.y
        t = self.times
        h = t[1] - t[0]

        dx1 = []
        dy1 = []
        dx2 = []
        dy2 = []
        k = []
        
        # dx1
        for i in range(1, len(t) - 1):
            dx1.append((x[i+1] - x[i-1]) / (2 * h))

        # dy1
        for i in range(1, len(t) - 1):
            dy1.append((y[i+1] - y[i-1]) / (2 * h))

        # dx2
        for i in range(1, len(t) - 1):
            dx2.append((x[i+1] - 2 * x[i] + x[i-1]) / (h ** 2))

        # dy2
        for i in range(1, len(t) - 1):
            dy2.append((y[i+1] - 2 * y[i] + y[i-1]) / (h ** 2))

        for i in range(len(t) - 2):
            k.append(abs(dx1[i] * dy2[i] - dx2[i] * dy1[i]) / (dx1[i] ** 2 + dy1[i] ** 2) ** 1.5)
        
        k_ready = [['t', 'k']]
        for i in range(len(k)):
            k_ready.append([t[i], k[i]])

        k_max = max(k)
        
        return [t[1:-1], k], k_ready, k_max
    
    def get_radius_distribution(self):
        r = self.r
        rings_num = 10
        rmin = min(r)
        rmax = max(r)
        r_avg = sum(r) / len(r)
        r_median = np.median(r)
        r_hist, rings_edges = np.histogram(r, rings_num)

        return r, rings_num, r_avg, r_median, rmin, rmax