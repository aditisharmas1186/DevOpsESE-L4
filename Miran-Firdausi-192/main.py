"""CLI entrypoint for the simple calculator.

Usage examples:
  python main.py add 1 2 3
  python main.py sub 5 2
  python main.py mul 2 3 4
  python main.py div 10 2
  python main.py pow 2 3
  python main.py mod 10 3

This script parses the operation and numeric operands and prints the result.
Exit code 0 on success, non-zero on error.
"""

import argparse
import sys
from typing import List

from calc import add, subtract, multiply, divide, power, mod


def _format_result(res):
    # Print integers without trailing .0 when possible
    if isinstance(res, float) and res.is_integer():
        return str(int(res))
    return str(res)


def main(argv: List[str] = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    parser = argparse.ArgumentParser(prog="smartcalc")
    parser.add_argument(
        "op",
        choices=["add", "sub", "mul", "div", "pow", "mod"],
        help="operation to perform",
    )
    parser.add_argument("numbers", nargs="+", help="numbers for the operation")
    args = parser.parse_args(argv)

    try:
        nums = [float(x) for x in args.numbers]
    except ValueError:
        print("Error: all operands must be numbers", file=sys.stderr)
        return 2

    try:
        if args.op == "add":
            result = add(*nums)
        elif args.op == "sub":
            if len(nums) != 2:
                print("sub requires exactly 2 operands", file=sys.stderr)
                return 2
            result = subtract(nums[0], nums[1])
        elif args.op == "mul":
            result = multiply(*nums)
        elif args.op == "div":
            if len(nums) != 2:
                print("div requires exactly 2 operands", file=sys.stderr)
                return 2
            result = divide(nums[0], nums[1])
        elif args.op == "pow":
            if len(nums) != 2:
                print("pow requires exactly 2 operands", file=sys.stderr)
                return 2
            result = power(nums[0], nums[1])
        elif args.op == "mod":
            if len(nums) != 2:
                print("mod requires exactly 2 operands", file=sys.stderr)
                return 2
            # mod works with ints
            result = mod(int(nums[0]), int(nums[1]))
        else:
            print(f"Unknown operation: {args.op}", file=sys.stderr)
            return 2

        print(_format_result(result))
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
