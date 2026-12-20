import json
import sys
from pathlib import Path

if __package__:
    from .field import field
    from .unique import Unique
    from .gen_random import gen_random
    from .print_result import print_result
    from .cm_timer import cm_timer_1
else:
    from field import field
    from unique import Unique
    from gen_random import gen_random
    from print_result import print_result
    from cm_timer import cm_timer_1


@print_result
def f1(arg):
    return sorted(Unique(field(arg, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(arg):
    return list(filter(lambda x: x.casefold().split()[:1] == ["программист"], arg))


@print_result
def f3(arg):
    return list(map(lambda x: f"{x} с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100_000, 200_000)
    return [f"{job}, зарплата {salary} руб." for job, salary in zip(arg, salaries)]


def main(path):
    with open(path, encoding="utf-8-sig") as file:
        data = json.load(file)
    with cm_timer_1():
        return f4(f3(f2(f1(data))))


if __name__ == "__main__":
    sample = Path(__file__).with_name("sample_data.json")
    main(sys.argv[1] if len(sys.argv) > 1 else sample)
