"""Day 1 - 10 practice snippets: data types, strings, lists, dicts, loops.

Each snippet is a small, self-contained function. Run this file directly to
see every snippet's output, or import individual functions to poke at them
in a REPL.
"""


# 1. Data types: every one of Python's core built-in types in one place.
def snippet_01_data_types() -> None:
    an_int = 42
    a_float = 3.14
    a_bool = True
    a_string = "hello"
    a_list = [1, 2, 3]
    a_tuple = (1, 2, 3)
    a_dict = {"a": 1}
    a_set = {1, 2, 3}
    none_value = None

    for value in (an_int, a_float, a_bool, a_string, a_list, a_tuple, a_dict, a_set, none_value):
        print(f"{value!r:>20}  ->  {type(value).__name__}")


# 2. String basics: slicing, case, split/join, f-strings.
def snippet_02_strings() -> None:
    s = "Forward Deployed Engineer"
    print(s[:7])                       # slicing
    print(s.lower())
    print(s.upper())
    words = s.split()                  # -> ['Forward', 'Deployed', 'Engineer']
    print(words)
    print("-".join(words))             # 'Forward-Deployed-Engineer'
    name, hours = "Sandeep", 4
    print(f"{name} studied for {hours} hours today.")


# 3. String formatting edge cases that trip people up.
def snippet_03_string_formatting() -> None:
    pi = 3.14159265
    print(f"{pi:.2f}")                 # 3.14
    print(f"{1234567:,}")              # 1,234,567
    print(f"{'right':>10}|")           # '     right|'
    print(f"{'left':<10}|")            # 'left      |'


# 4. Lists: building, mutating, slicing, comprehensions.
def snippet_04_lists() -> None:
    nums = [1, 2, 3, 4, 5]
    nums.append(6)
    nums.insert(0, 0)
    print(nums)                        # [0, 1, 2, 3, 4, 5, 6]
    print(nums[2:5])                   # slicing: [2, 3, 4]
    print(nums[::-1])                  # reversed: [6, 5, 4, 3, 2, 1, 0]
    squares = [n * n for n in nums if n % 2 == 0]
    print(squares)                     # list comprehension


# 5. Dicts: building, .get with a default, iterating items.
def snippet_05_dicts() -> None:
    student = {"name": "Sandeep", "track": "FDE", "week": 1}
    student["day"] = 1
    print(student)
    print(student.get("missing_key", "default value"))
    for key, value in student.items():
        print(f"  {key} = {value}")
    # merging two dicts (Python 3.9+)
    extra = {"hours": 4}
    merged = student | extra
    print(merged)


# 6. Loops: for/while, enumerate, break/continue.
def snippet_06_loops() -> None:
    for i, day in enumerate(["Mon", "Tue", "Wed"], start=1):
        print(f"Day {i}: {day}")

    n = 0
    total = 0
    while n < 10:
        n += 1
        if n % 2 == 0:
            continue                  # skip even numbers
        if n > 7:
            break                     # stop early
        total += n
    print("total of odd numbers up to 7:", total)   # 1+3+5+7 = 16


# 7. Nested data: a list of dicts, the shape you'll see constantly from APIs.
def snippet_07_nested_data() -> None:
    tickets = [
        {"id": 1, "title": "Login broken", "priority": "high"},
        {"id": 2, "title": "Typo on homepage", "priority": "low"},
        {"id": 3, "title": "Server crash", "priority": "high"},
    ]
    high_priority = [t["title"] for t in tickets if t["priority"] == "high"]
    print(high_priority)               # ['Login broken', 'Server crash']


# 8. Functions: default args, *args, **kwargs, type hints.
def snippet_08_functions() -> None:
    def greet(name: str, greeting: str = "Hello") -> str:
        return f"{greeting}, {name}!"

    def total(*numbers: float) -> float:
        return sum(numbers)

    def describe(**fields: object) -> str:
        return ", ".join(f"{k}={v}" for k, v in fields.items())

    print(greet("Sandeep"))
    print(greet("Sandeep", greeting="Namaste"))
    print(total(1, 2, 3, 4))
    print(describe(name="Sandeep", track="FDE"))


# 9. Error handling: try/except/else/finally, custom exceptions.
def snippet_09_error_handling() -> None:
    class InvalidTicketError(ValueError):
        pass

    def parse_priority(value: str) -> str:
        allowed = {"low", "medium", "high"}
        if value not in allowed:
            raise InvalidTicketError(f"{value!r} is not a valid priority")
        return value

    for candidate in ("high", "urgent"):
        try:
            result = parse_priority(candidate)
        except InvalidTicketError as exc:
            print(f"rejected: {exc}")
        else:
            print(f"accepted: {result}")
        finally:
            print(f"  checked {candidate!r}")


# 10. Classes: a minimal OOP example (this maps closely to a C# class).
def snippet_10_classes() -> None:
    class Ticket:
        def __init__(self, title: str, priority: str = "medium") -> None:
            self.title = title
            self.priority = priority
            self.is_closed = False

        def close(self) -> None:
            self.is_closed = True

        def __repr__(self) -> str:
            state = "closed" if self.is_closed else "open"
            return f"Ticket({self.title!r}, {self.priority}, {state})"

    t = Ticket("Login broken", priority="high")
    print(t)
    t.close()
    print(t)


SNIPPETS = [
    snippet_01_data_types,
    snippet_02_strings,
    snippet_03_string_formatting,
    snippet_04_lists,
    snippet_05_dicts,
    snippet_06_loops,
    snippet_07_nested_data,
    snippet_08_functions,
    snippet_09_error_handling,
    snippet_10_classes,
]


def main() -> None:
    for i, snippet in enumerate(SNIPPETS, start=1):
        print(f"\n--- snippet {i}: {snippet.__name__} ---")
        snippet()


if __name__ == "__main__":
    main()
