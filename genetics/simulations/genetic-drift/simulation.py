"""Neutral Wright-Fisher diploid allele-count simulation."""
import random


def trajectory(population, initial_count, generations, seed=42):
    if any(type(x) is not int for x in (population, initial_count, generations)):
        raise ValueError("integer population, count and generations required")
    copies = 2 * population
    if population <= 0 or not 0 <= initial_count <= copies or generations < 0:
        raise ValueError("invalid population, count or generation number")
    rng = random.Random(seed)
    count = initial_count
    result = [count]
    for _ in range(generations):
        p = count / copies
        count = sum(rng.random() < p for _ in range(copies))
        result.append(count)
    return result


if __name__ == "__main__":
    print("generation,allele_count,frequency")
    for i, count in enumerate(trajectory(25, 25, 100)):
        print(i, count, count / 50, sep=",")
