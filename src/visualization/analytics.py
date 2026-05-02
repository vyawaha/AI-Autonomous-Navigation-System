import matplotlib.pyplot as plt
import os

# Create output folder automatically
os.makedirs("images/outputs", exist_ok=True)


def generate_performance_graph():

    simulation_runs = [1, 2, 3, 4, 5]

    execution_time = [0.9, 0.8, 0.7, 0.6, 0.5]

    plt.figure(figsize=(8, 5))

    plt.plot(
        simulation_runs,
        execution_time,
        marker='o'
    )

    plt.xlabel("Simulation Runs")

    plt.ylabel("Execution Time (seconds)")

    plt.title("Navigation Performance Analysis")

    plt.grid(True)

    plt.savefig(
        "images/outputs/performance_analysis.png"
    )

    plt.close()

    print("Performance graph generated successfully.")