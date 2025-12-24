from Statistics import Statistics
from random import randint
from tabulate import tabulate

import matplotlib.pyplot as plt
import matplotlib.animation as anime


class Graphics:
    def __init__(self, planets):
        self.planets = planets
        self.colors = ['red', 'blue', 'green', 'orange', 'purple', 'black', 'grey', 'yellow']


    def animate_paths(self):
        fig, ax = plt.subplots()
        planet_amount = len(self.planets)
        steps = int(self.planets[0].tf / self.planets[0].h)

        all_times = []
        all_states = []
        lines = []
        dots = []
        
        for i, planet in enumerate(self.planets):
            times, states = planet.times, planet.states
            all_times.append(times)
            all_states.append(states)
            line, = ax.plot(states[:, 2], states[:, 3], alpha=0.7)
            lines.append(line)
            dot = ax.scatter([], [], s=randint(50, 200), color=self.colors[i % len(self.colors)])
            dots.append(dot)
        
        def update(frame):
            for i in range(planet_amount):
                lines[i].set_data(all_states[i][:frame, 2], all_states[i][:frame, 3])
                
                if frame < len(all_states[i]):
                    dots[i].set_offsets([[all_states[i][frame, 2], all_states[i][frame, 3]]])
                else:
                    dots[i].set_offsets([])
                    
            return lines + dots
    
        ani = anime.FuncAnimation(fig, update, frames=steps, interval=30, blit=False)
        plt.axis('equal')
        plt.grid()
        plt.show()


    def plot_data(self):
        planet1 = self.planets[0]
        print(f'The interval h is {planet1.h}\n The amount of steps is {planet1.tf / planet1.h}')
        
        planet1_statistics = Statistics(planet1)
        speed = planet1_statistics.get_speed()
        print(f'THE STATISTICS OF SPEED DEPENDED ON TIME\n Average speed: {speed[1]}\n Max speed: {tabulate([speed[2]])}\n The table of speed: {tabulate(speed[3])}')
        plt.subplot(2, 2, 1)
        plt.xlim(-1, 16)
        plt.ylim(-30, 30)
        plt.plot(speed[0][0], speed[0][1])
        plt.scatter(speed[2][0], speed[2][1], s=100, color='red')
        plt.axhline(y=speed[1], color='green', linestyle='--')
        plt.title('Speed')
        plt.xlabel('h')
        plt.ylabel('v')
        plt.axis('equal')
        plt.grid()

        theta_dif = planet1_statistics.get_angle_speed()
        print(f'THE STATISTICS OF ANGLE SPEED\n Average angle speed: {theta_dif[0][1][0]}\n The table of angle speed: {tabulate(theta_dif[1])}')
        plt.subplot(2, 2, 2)
        plt.xlim(-1, 16)
        plt.ylim(-30, 30)
        plt.plot(theta_dif[0][0], theta_dif[0][1])
        plt.axhline(y=theta_dif[0][1][0], color='green', linestyle='--')
        plt.title('Angle speed')
        plt.xlabel('h')
        plt.ylabel('Theta')
        plt.axis('equal')
        plt.grid()

        curvature = planet1_statistics.get_curvature()
        print(f'THE STATISTICS OF CURVATURE ALONG THE PATH\n The max curvature: {curvature[2]}\n The table of curvature: {tabulate(curvature[1])}')
        plt.subplot(2, 2, 3)
        plt.xlim(-1, 40)
        plt.ylim(-30, 60)
        plt.plot(curvature[0][0], curvature[0][1])
        plt.title('Curvature along path')
        plt.xlabel('h')
        plt.ylabel('curvature')
        plt.axis('equal')
        plt.grid()

        radius_distribution = planet1_statistics.get_radius_distribution()
        print(f'THE STATISTICS OF RADIUS DISTRIBUTION\n Average radius: {radius_distribution[2]}\n Radius median: {radius_distribution[3]}\n {radius_distribution[0]}\n {radius_distribution[1]}\n Max radius is {radius_distribution[4]} and Min radius is {radius_distribution[5]}')
        plt.subplot(2, 2, 4)
        plt.xlim(-1, 16)
        plt.ylim(-30, 30)
        plt.hist(radius_distribution[0], radius_distribution[1], edgecolor = 'black')
        plt.title('Radius Distribution')
        plt.axis('equal')
        plt.xlabel('Radius')
        plt.ylabel('Amount of points')

        plt.tight_layout()
        plt.show()
    