
"""
Lab: "Write It Down Once" -- Dynamic Programming

Part 1: Measure the waste (naive recursive knapsack + call counter)
Part 2: Fill the grid instead (bottom-up DP knapsack)
Part 3: Point the same technique somewhere else (longest common
        substring vs longest common subsequence)

All data below is hardcoded -- no randomness, no file I/O.
The naive recursion is capped at 18 items so it finishes well inside
the autograder's time budget (2**18 is roughly half a million calls).
"""


# ---------------------------------------------------------------------------
# Part 1: Measure the waste
# ---------------------------------------------------------------------------

def naive_knapsack(items, capacity, index, counter):
    """
    Naive recursive 0/1 knapsack: at each item, either take it or don't,
    and return the best value achievable from items[index:] given the
    remaining capacity.

    items: list of (weight, value) tuples
    capacity: remaining capacity (int)
    index: index of the current item being considered
    counter: a one-element list, e.g. [0], used to count every call
             made to this function (increment counter[0] each call)

    Returns: best value achievable (int)
    """
    # Count every time the function runs
    counter[0] += 1

    # Stop if there are no items left or no space
    if index >= len(items) or capacity <= 0:
        return 0

    weight, value = items[index]

    # Try skipping the item
    skip = naive_knapsack(items, capacity, index + 1, counter)

    # Try taking the item if it fits
    if weight <= capacity:
        take = value + naive_knapsack(
            items, capacity - weight, index + 1, counter
        )
        return max(skip, take)

    return skip


# ---------------------------------------------------------------------------
# Part 2: Fill the grid instead
# ---------------------------------------------------------------------------

def dp_knapsack(items, capacity):
    """
    Bottom-up dynamic programming knapsack.

    Build a grid with one row per item (plus a row 0 for "no items yet")
    and one column per capacity value from 0 to capacity.

    Returns: (grid, best_value) where grid is a list of lists and
             best_value is the value in the bottom-right cell.
    """
    # grid[i][j] shows the best value using the first i items
    # with a bag that can hold j weight.

    rows = len(items) + 1
    cols = capacity + 1

    # Create the grid with zeros
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # Fill the grid one row at a time
    for i in range(1, rows):
        weight, value = items[i - 1]

        for j in range(1, cols):
            if weight <= j:
                grid[i][j] = max(
                    grid[i - 1][j],
                    value + grid[i - 1][j - weight]
                )
            else:
                grid[i][j] = grid[i - 1][j]

    best_value = grid[rows - 1][cols - 1]
    return grid, best_value


def print_grid(grid):
    """
    Print the grid in a readable, row-by-row format so students can
    actually look at the values that were computed.
    """
    # Print each row with its number
    for i, row in enumerate(grid):
        print("row", i, ":", row)


# ---------------------------------------------------------------------------
# Part 3: Point the same technique somewhere else
# ---------------------------------------------------------------------------

def longest_common_substring(a, b):
    """
    Return the longest common SUBSTRING of a and b (letters must be
    consecutive in both strings).

    Build a grid where grid[i][j] is 0 on a mismatch between a[i-1] and
    b[j-1], and grid[i-1][j-1] + 1 on a match. Track the largest value
    seen anywhere in the grid and the substring that produced it.
    """
    # Create the grid
    rows = len(a) + 1
    cols = len(b) + 1
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    max_len = 0
    end_index = 0

    # Compare each letter
    for i in range(1, rows):
        for j in range(1, cols):
            if a[i - 1] == b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1

                if grid[i][j] > max_len:
                    max_len = grid[i][j]
                    end_index = i
            else:
                grid[i][j] = 0

    # Return the longest matching part
    return a[end_index - max_len:end_index]


def longest_common_subsequence(a, b):
    """
    Return the longest common SUBSEQUENCE of a and b (letters do NOT need
    to be consecutive, just in the same relative order).

    Same grid shape as longest_common_substring, but a different rule:
    on a match, grid[i][j] = grid[i-1][j-1] + 1; on a mismatch,
    grid[i][j] = max(grid[i-1][j], grid[i][j-1]).
    """
    # Create the grid
    rows = len(a) + 1
    cols = len(b) + 1
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # Fill the grid
    for i in range(1, rows):
        for j in range(1, cols):
            if a[i - 1] == b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
            else:
                grid[i][j] = max(
                    grid[i - 1][j], grid[i][j - 1]
                )

    # Go backwards to find the matching letters
    i = len(a)
    j = len(b)
    result = []

    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            result.append(a[i - 1])
            i -= 1
            j -= 1
        elif grid[i - 1][j] >= grid[i][j - 1]:
            i -= 1
        else:
            j -= 1

    result.reverse()
    return "".join(result)


# ---------------------------------------------------------------------------
# Entry point -- hardcoded, deterministic scaffolding
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # 20 hardcoded (weight, value) items. Naive recursion is capped at the
    # first 18 of these to stay inside the autograder's time budget.
    items = [
        (2, 3), (3, 4), (4, 5), (5, 6), (9, 10),
        (1, 1), (6, 7), (7, 8), (8, 9), (10, 11),
        (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
        (7, 7), (8, 8), (9, 9), (10, 10), (1, 2),
    ]
    capacity = 50

    print("Part 1: Measure the waste")

    # Run the naive recursion on growing subsets of items: 3, 10, 18.
    # (Not 20 -- 18 keeps 2**n calls around half a million, well inside
    # the 15-second test budget; 20+ would risk blowing it.)
    for n in [3, 10, 18]:
        subset = items[:n]
        counter = [0]
        naive_knapsack(subset, capacity, 0, counter)
        print(n)
        print(counter[0])

    # The calls grow really fast as more items are added.
    # Each new item can almost double the number of calls.
    print("The number of calls grows fast and almost doubles with each item.")

    print("Part 2: Fill the grid instead")

    # Use the same 18-item slice for a fair naive-vs-DP comparison.
    comparison_items = items[:18]
    comparison_counter = [0]
    naive_knapsack(comparison_items, capacity, 0, comparison_counter)

    grid, best_value = dp_knapsack(comparison_items, capacity)
    print_grid(grid)
    print(best_value)

    num_cells = (len(comparison_items) + 1) * (capacity + 1)
    print(comparison_counter[0])
    print(num_cells)

    print("Part 3: Point the same technique somewhere else")

    # The book's example pair, plus one more to show the substring vs
    # subsequence disagreement.
    word_a = "hish"
    word_b = "fish"
    word_c = "vista"

    substring_ab = longest_common_substring(word_a, word_b)
    subsequence_ab = longest_common_subsequence(word_a, word_b)
    print(substring_ab)
    print(subsequence_ab)

    substring_ac = longest_common_substring(word_a, word_c)
    subsequence_ac = longest_common_subsequence(word_a, word_c)
    print(substring_ac)
    print(subsequence_ac)

    # A substring needs letters to be right next to each other.
    # A subsequence can skip letters as long as the order stays the same.
    # These two pairs happen to have equal results, but other pairs may not.
    print("Substring needs consecutive letters, but subsequence allows gaps.")

    # Reflection:
    # 1. A problem needs smaller subproblems that can be solved
    #    and reused without doing the same work again.
    #
    # 2. Git diff uses a similar idea. It compares lines in files
    #    to find what changed without checking every possible match.
