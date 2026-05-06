import random


def generate_job_file(num_jobs, filename="job.txt"):
    """
    Generates a text file with random job burst times,
    containing only the Job ID and burst time pairs.
    """
    # Using a range of 1 to 25 to satisfy the requirement of
    # the maximum job length being at least 20.
    min_burst = 1
    max_burst = 25

    try:
        with open(filename, 'w') as f:
            for i in range(1, num_jobs + 1):
                burst_time = random.randint(min_burst, max_burst)
                # Writes the job name and burst time on separate lines
                f.write(f"Job{i}\n")
                f.write(f"{burst_time}\n")

        print(f"Success! Generated '{filename}' containing {num_jobs} jobs.")

    except Exception as e:
        print(f"An error occurred while writing the file: {e}")


# --- Testing the Generator ---
#generate_job_file(5)  # Generates a 5-job file
#generate_job_file(10)  # Generates a 10-job file
generate_job_file(15)  # Generates a 15-job file