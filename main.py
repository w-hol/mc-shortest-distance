import itertools
import math
import re

def extract_coordinates(s):
    s = s.replace(",", "")
    # /tp format
    m = re.search(r"/tp\s+(-?\d+)\s+~\s+(-?\d+)", s)
    if m:
        return float(m.group(1)), float(m.group(2))
    # X: ... Z: ... format (find all X and Z)
    m = re.findall(r"X:\s*(-?\d+)\s*Z:\s*(-?\d+)", s)
    if m:
        x, z = m[-1]
        return float(x), float(z)
    # General: find all numbers, use last two
    nums = re.findall(r"-?\d+", s)
    if len(nums) >= 2:
        x, y = nums[-2], nums[-1]
        return float(x), float(y)
    return None

def read_point(prompt):
    while True:
        s = input(prompt)
        if not s.strip():
            return None
        pt = extract_coordinates(s.strip())
        if pt:
            return pt
        print("Please enter coordinates as: x y, or in supported formats.")


def euclidean(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])


def total_path_length(path):
    return sum(euclidean(path[i], path[i+1]) for i in range(len(path)-1))


def main():
    print("Enter start point (x y):")
    start = None
    while start is None:
        start = read_point("")

    print("Enter end point (x y):")
    end = None
    while end is None:
        end = read_point("")

    print("Enter intermediate points (x y), one per line. Press Enter on an empty line to finish:")
    points = []
    while True:
        pt = read_point("")
        if pt is None:
            break
        points.append(pt)

    if not points:
        print("No intermediate points entered. Path is just start -> end.")
        print(f"Path: {start} -> {end}")
        print(f"Distance: {euclidean(start, end):.2f}")
        return

    min_length = None
    min_path = None
    for perm in itertools.permutations(points):
        path = [start] + list(perm) + [end]
        length = total_path_length(path)
        if min_length is None or length < min_length:
            min_length = length
            min_path = path

    print("Shortest path:")
    for pt in min_path:
        print(pt)
    print(f"Total distance: {min_length:.2f}")

if __name__ == "__main__":
    main()
