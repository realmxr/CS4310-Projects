# Round Robin scheduling algorithm implementation (with Time Slice = 2)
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

    # Time slice is set for 2 for this implementation
    time_slice = 2
    print(f"\nRound-Robin (RR-2) Execution")

    for filename in filenames:
        # Parse all jobs for the current input file
        jobs = read_jobs(filename)
        if not jobs:
            continue

        # Initialize time tracking and turnaround time
        current_time = 0
        total_turnaround_time = 0
        num_jobs = len(jobs)

        # Queue tracks each job's remaining runtime across time slices
        job_queue = [{"name": j["name"], "burstTime": j["burstTime"], "remainingTime": j["burstTime"]} for j in jobs]

        while len(job_queue) > 0:
            # Pop the next ready job and give it one time slice
            job = job_queue.pop(0)

            # Check if the job can finish within the time slice or if it needs to be re-queued
            if job["remainingTime"] > time_slice:
                # Run the job for one time slice and update its remaining time
                print(f"Job selected: {job['name']:<6} | Start: {current_time:<4} | Stop: {current_time + time_slice}")
                current_time += time_slice
                job["remainingTime"] -= time_slice
                # Place it at the back of the queue
                job_queue.append(job)

            else:
                # Run the job to completion and calculate turnaround time
                print(
                    f"Job selected: {job['name']:<6} | Start: {current_time:<4} | Stop: {current_time + job['remainingTime']}")
                current_time += job["remainingTime"]
                completion_time = current_time

                # Add the completion time to the total turnaround time
                total_turnaround_time += completion_time
                job["remainingTime"] = 0

        # Average turnaround time across all jobs in this file
        average_turnaround_time = total_turnaround_time / num_jobs
        print(f">> Average Turnaround Time for {filename}: {average_turnaround_time:.2f}")

        # Write only the latest run's average to file (used for trials)
        with open("rr2_out.txt", "w") as f:
            f.write(str(average_turnaround_time))


if __name__ == "__main__":
    main()