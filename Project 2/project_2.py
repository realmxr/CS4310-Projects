import random
import matplotlib.pyplot as plt


# --- Part 1: Generate Testing Data ---
def generate_testing_data(filename="TestingData.txt", num_strings=50, length=30, num_pages=8):
    with open(filename, 'w') as f:
        for _ in range(num_strings):
            ref_string = [random.randint(0, num_pages - 1) for _ in range(length)]
            f.write(" ".join(map(str, ref_string)) + "\n")
    print(f"Generated {num_strings} reference strings in {filename}")


# --- Part 2: Page Replacement Algorithms ---
def fifo(ref_string, frames_count, debug=False):
    frames = []
    faults = 0
    for page in ref_string:
        if page not in frames:
            faults += 1
            if len(frames) == frames_count:
                frames.pop(0)
            frames.append(page)
            if debug: print(f"Page {page}: Fault! Frames: {frames}")
        else:
            if debug: print(f"Page {page}: Hit!   Frames: {frames}")
    return faults


def lru(ref_string, frames_count, debug=False):
    frames = []
    faults = 0
    for page in ref_string:
        if page in frames:
            frames.remove(page)
            frames.append(page)
            if debug: print(f"Page {page}: Hit!   Frames: {frames}")
        else:
            faults += 1
            if len(frames) == frames_count:
                frames.pop(0)
            frames.append(page)
            if debug: print(f"Page {page}: Fault! Frames: {frames}")
    return faults


def optimal(ref_string, frames_count, debug=False):
    frames = []
    faults = 0
    for i, page in enumerate(ref_string):
        if page not in frames:
            faults += 1
            if len(frames) == frames_count:
                # Replace the page that is used farthest in the future.
                farthest_use = -1
                page_to_replace = -1
                for f_page in frames:
                    try:
                        next_use = ref_string[i + 1:].index(f_page)
                    except ValueError:
                        next_use = float('inf')  # Will not be used again

                    if next_use > farthest_use:
                        farthest_use = next_use
                        page_to_replace = f_page

                frames.remove(page_to_replace)
            frames.append(page)
            if debug: print(f"Page {page}: Fault! Frames: {frames}")
        else:
            if debug: print(f"Page {page}: Hit!   Frames: {frames}")
    return faults


# --- Part 3: Performance Analysis & Graphing ---
def run_experiments():
    generate_testing_data()

    with open("TestingData.txt", 'r') as f:
        ref_strings = [[int(x) for x in line.split()] for line in f]

    frame_sizes = [3, 4, 5, 6]

    # Use predefined test cases when available; otherwise fall back to generated data.
    try:
        with open("TestCases.txt", 'r') as f:
            test_cases = [[int(x) for x in line.split()] for line in f]
    except FileNotFoundError:
        test_cases = ref_strings[:len(frame_sizes)] if len(ref_strings) >= len(frame_sizes) else ref_strings

    # Pair each frame size with one test case so the verification output stays compact.
    print("\n--- TEST CASES FOR EACH FRAME SIZE ---")
    if len(test_cases) >= len(frame_sizes):
        for size, test_case in zip(frame_sizes, test_cases[:len(frame_sizes)]):
            print(f"\nFrame Size {size}")
            print("     Reference String:")
            print(f"     {' '.join(map(str, test_case))}")
    else:
        print("\nWarning: Fewer than 4 test cases available. Using available cases.")
        for size, test_case in zip(frame_sizes, test_cases):
            print(f"\nFrame Size {size}")
            print("     Reference String:")
            print(f"     {' '.join(map(str, test_case))}")

    # Show the page-by-page behavior for the same test cases used above.
    print("\n--- SAMPLE EXECUTION FOR EACH FRAME SIZE ---")
    if len(test_cases) >= len(frame_sizes):
        for size, test_case in zip(frame_sizes, test_cases[:len(frame_sizes)]):
            print(f"\nFrame Size {size}:")
            print(f"FIFO Execution:")
            fifo(test_case, size, debug=True)
            print(f"LRU Execution:")
            lru(test_case, size, debug=True)
            print(f"OPT Execution:")
            optimal(test_case, size, debug=True)

    results = {
        'FIFO': {3: [], 4: [], 5: [], 6: []},
        'LRU': {3: [], 4: [], 5: [], 6: []},
        'OPT': {3: [], 4: [], 5: [], 6: []}
    }

    # Run the bulk 50 trials
    for ref_string in ref_strings:
        for size in frame_sizes:
            results['FIFO'][size].append(fifo(ref_string, size))
            results['LRU'][size].append(lru(ref_string, size))
            results['OPT'][size].append(optimal(ref_string, size))

    # Each frame size average is based on the 50 generated reference strings.
    avg_results = {alg: [] for alg in results}
    print("\n--- PERFORMANCE ANALYSIS RESULTS ---")
    print("Frames | FIFO Avg | LRU Avg | OPT Avg")
    for size in frame_sizes:
        fifo_avg = sum(results['FIFO'][size]) / 50
        lru_avg = sum(results['LRU'][size]) / 50
        opt_avg = sum(results['OPT'][size]) / 50

        avg_results['FIFO'].append(fifo_avg)
        avg_results['LRU'].append(lru_avg)
        avg_results['OPT'].append(opt_avg)

        print(f"  {size}    |  {fifo_avg:.2f}   |  {lru_avg:.2f}  |  {opt_avg:.2f}")

    # Plotting of FIFO, LRU, and OPT average page faults against frame sizes.
    plt.figure(figsize=(10, 6))
    plt.plot(frame_sizes, avg_results['FIFO'], marker='o', label='FIFO', color='blue')
    plt.plot(frame_sizes, avg_results['LRU'], marker='^', label='LRU', color='red')
    plt.plot(frame_sizes, avg_results['OPT'], marker='s', label='Optimal', color='green')

    #
    plt.title('Comparison of Page Replacement Algorithms')
    plt.xlabel('Page Frame Size')
    plt.ylabel('Average Number of Page Faults')
    plt.xticks(frame_sizes)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    run_experiments()