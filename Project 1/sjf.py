# Shortest Job First (SJF) scheduling algorithm implementation
import sys

# Reads jobs from a file and returns a list of dictionaries with job name and burst time
def read_jobs(filename):
    jobs = []
    with open(filename, 'r') as f:
        lines = f.readlines()
        # Job files are stored as alternating lines: name, then burst time
        for i in range(0, len(lines), 2):
            name = lines[i].strip()
            burst = int(lines[i + 1].strip())
            jobs.append({"name": name, "burstTime": burst})

    return jobs


def main():
    # Choose which files to use for processing.
    filenames = ["job_5.txt", "job_10.txt", "job_15.txt"] # Initial testing

    # If a filename is passed, run only that file (used by trial script)
    if len(sys.argv) > 1:
        filenames = [sys.argv[1]]

    print("\nSJF Execution\n")

    for filename in filenames:
        # Parse all jobs for the current input file.
        jobs = read_jobs(filename)
        if not jobs:
            continue

        # Sort jobs by burst time (shortest first)
        jobs.sort(key=lambda x: x["burstTime"])

        # Initialize time tracking and turnaround time
        current_time = 0
        total_turnaround_time = 0
        num_jobs = len(jobs)

        # Run each job and record its start and stop times
        for job in jobs:
            start_time = current_time
            current_time += job["burstTime"]
            completion_time = current_time
            total_turnaround_time += completion_time

            print(f"Job selected: {job['name']:<6} | Start: {start_time:<4} | Stop: {current_time}")

        # Average turnaround time across all jobs in this file
        average_turnaround_time = total_turnaround_time / num_jobs
        print(f">> Average Turnaround Time for {filename}: {average_turnaround_time:.2f}")

        # Write only the latest run's average to file (used for trials)
        with open("sjf_out.txt", "w") as f:
            f.write(str(average_turnaround_time))


if __name__ == "__main__":
    main()