import csv
import matplotlib.pyplot as plt


def main():
    filename = "performance_results.csv"

    # Lists to hold our extracted data
    sizes = []
    fcfs_data = []
    sjf_data = []
    rr2_data = []
    rr5_data = []

    # 1. Read the data from the CSV file
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)  # Skip the header row

            for row in reader:
                # Extract the numeric part of "5 jobs", etc.
                size_val = int(row[0].split()[0])
                sizes.append(size_val)

                # Extract the average turnaround times as floats
                fcfs_data.append(float(row[1]))
                sjf_data.append(float(row[2]))
                rr2_data.append(float(row[3]))
                rr5_data.append(float(row[4]))

        print(f"Successfully read data from {filename}.")

    except FileNotFoundError:
        print(f"Error: {filename} not found. Ensure it is in the same folder.")
        return
    except Exception as e:
        print(f"An error occurred reading the CSV: {e}")
        return

    # Dictionary to help loop through individual graphs
    algorithms = {
        "FCFS": (fcfs_data, "blue", "o"),
        "SJF": (sjf_data, "green", "s"),
        "RR-2": (rr2_data, "red", "^"),
        "RR-5": (rr5_data, "purple", "d")
    }

    print("Generating graphs...")

    # 2. Generate the 4 Individual Graphs
    for algo_name, (data, color, marker) in algorithms.items():
        plt.figure(figsize=(6, 4))
        plt.plot(sizes, data, marker=marker, color=color, linestyle='-', linewidth=2, markersize=8)

        plt.title(f"{algo_name} Performance Analysis", fontsize=14, fontweight='bold')
        plt.xlabel("Input Size (# of jobs)", fontsize=12)
        plt.ylabel("Avg Turnaround Time (ms)", fontsize=12)

        # Ensure the x-axis only shows our exact input sizes
        plt.xticks(sizes)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()

        # Save the graph
        output_name = f"{algo_name}_Graph.png"
        plt.savefig(output_name, dpi=300)  # dpi=300 makes it high quality for Word docs
        plt.close()
        print(f" -> Saved {output_name}")

    # 3. Generate the 1 Combined Graph
    plt.figure(figsize=(8, 6))

    for algo_name, (data, color, marker) in algorithms.items():
        plt.plot(sizes, data, marker=marker, color=color, label=algo_name, linestyle='-', linewidth=2, markersize=8)

    plt.title("Comparison of CPU Scheduling Algorithms", fontsize=14, fontweight='bold')
    plt.xlabel("Input Size (# of jobs)", fontsize=12)
    plt.ylabel("Avg Turnaround Time (ms)", fontsize=12)
    plt.xticks(sizes)

    # Add a legend so we know which line is which
    plt.legend(loc="upper left", fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()

    output_name = "Combined_Algorithms_Graph.png"
    plt.savefig(output_name, dpi=300)
    plt.close()
    print(f" -> Saved {output_name}")

    print("\nSuccess! All 5 graphs have been created in your project folder.")


if __name__ == "__main__":
    main()