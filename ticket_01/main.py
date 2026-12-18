
import argparse
import math
import sys


def solve(a, b, c):
    "Действительные корни уравнения; двойной корень — один раз"
    d = b * b - 4 * a * c
    if d < 0:
        return []

    s = math.isqrt(d)
    if s * s != d:
        return sorted({(-b - math.sqrt(d)) / (2 * a),
                       (-b + math.sqrt(d)) / (2 * a)})

    roots = set()
    for num in (-b - s, -b + s):
        q, r = divmod(num, 2 * a)
        if r == 0:
            roots.add(q)
        else:
            roots.add(num / (2 * a))
    return sorted(roots)


def merge_sort(values):
    "Сортировка слиянием по возрастанию"
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])

    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()


def print_counts(roots):
    if len(roots) == 0:
        print("EMPTY")
        return
    counts = {}
    for r in roots:
        counts[r] = counts.get(r, 0) + 1
    first = True
    for root in sorted(counts):
        if not first:
            print(" ", end="")
        print(f"{root}:{counts[root]}", end="")
        first = False
    print()


def main():
    parser = argparse.ArgumentParser(description="Корни квадратных уравнений")
    parser.add_argument("--counts", action="store_true")
    parser.add_argument("--eq", type=int, nargs=3, action="append", required=True, metavar=("A", "B", "C"))
    args = parser.parse_args()

    roots = []
    no_roots = 0
    for a, b, c in args.eq:
        found = solve(a, b, c)
        if found:
            roots.extend(found)
        else:
            no_roots += 1

    print_list(merge_sort(roots))
    print(no_roots)
    if args.counts:
        print_counts(roots)
    return 0


if __name__ == "__main__":
    sys.exit(main())
