import subprocess
import sys
import unittest


def check(case, args, expected, stdin=""):
    result = subprocess.run([sys.executable, "main.py"] + args.split(),
                            input=stdin, text=True, capture_output=True, timeout=5)
    if expected is None:
        case.assertNotEqual(result.returncode, 0, result.stderr)
        return
    case.assertEqual(result.returncode, 0, result.stderr)
    lines = result.stdout.splitlines()
    targets = expected.splitlines()
    case.assertEqual(len(lines), len(targets), result.stdout)
    for i, line in enumerate(lines):
        actual = line.split()
        target = targets[i].split()
        case.assertEqual(len(actual), len(target), line)
        case.assertEqual(actual, target)


class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '--eq 1 0 -1 --eq 1 -2 1 --eq 1 0 1', '-1 1 1\n1')

    def test_case_02(self):
        check(self, '--eq 1 -4 4', '2\n0')

    def test_case_03(self):
        check(self, '--eq 1 0 2', 'EMPTY\n1')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--eq 1 0 -1 --eq 1 -2 1 --eq 1 0 1 --counts', '-1 1 1\n1\n-1:1 1:2')

    def test_case_02(self):
        check(self, '--eq 1 0 -4 --eq 1 -4 4 --counts', '-2 2 2\n0\n-2:1 2:2')


if __name__ == "__main__":
    unittest.main()