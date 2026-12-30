"""Binary division as abstract doubling. Synthetic educational model."""
import csv
import sys
def symbol_counts(steps):
    if not isinstance(steps,int) or not 0 <= steps <= 20:
        raise ValueError("steps must be between 0 and 20")
    return [2**i for i in range(steps+1)]

def rows():
    yield from enumerate(symbol_counts(6))


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["abstract_step","symbol_count"])
    writer.writerows(rows())
