from Graphics import Graphics
from Trajectory import PointState, Planet


class PlanetAnimation:
    def run(self):
        PLANET_AMOUNT = 5
        T0 = 0.0
        TF = 50
        H = 0.1

        planets = []
        for i in range(PLANET_AMOUNT):
            planet = Planet(T0, TF, H)
            planet.simulate_orbit()
            planets.append(planet)
            
        graphics = Graphics(planets)
        graphics.animate_paths()
        graphics.plot_data()


if __name__ == '__main__':
    App = PlanetAnimation()
    App.run()