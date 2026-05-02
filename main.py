from simulation.environment import GridEnvironment
from simulation.vehicle import Vehicle
from src.planner.astar import astar
from src.visualization.renderer import run_simulation
from src.visualization.analytics import generate_performance_graph
import os

# Create output folders
os.makedirs("outputs/paths", exist_ok=True)
os.makedirs("outputs/logs", exist_ok=True)


def save_path(path):

    with open(
        "outputs/paths/navigation_path.txt",
        "w"
    ) as file:

        for step in path:
            file.write(f"{step}\n")


def save_logs(message):

    with open(
        "outputs/logs/simulation_log.txt",
        "a"
    ) as file:

        file.write(message + "\n")


def main():

    env = GridEnvironment(rows=20, cols=20)

    start = (0, 0)
    goal = (19, 19)

    vehicle = Vehicle(start)

    save_logs("Simulation Started")

    path = astar(env.grid, start, goal)

    if path:

        print("Path Found:")
        print(path)

        save_logs("Path Successfully Generated")

        save_path(path)
        generate_performance_graph()
        run_simulation(env, vehicle, path, goal)

        save_logs("Vehicle Reached Destination")

    else:

        print("No Path Found")

        save_logs("Path Planning Failed")


if __name__ == "__main__":
    main()