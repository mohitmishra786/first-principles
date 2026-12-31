"""Largest value in each window, keeping only values that could still win."""
from collections import deque


def window_max(values, width):
    if width < 1:
        raise ValueError("width must be positive")
    # Positions are in order. Their values never increase from left to right.
    candidates, answers = deque(), []
    for now, value in enumerate(values):
        while candidates and values[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(now)
        if candidates[0] <= now - width:
            candidates.popleft()
        if now >= width - 1:
            answers.append(values[candidates[0]])
    return answers


def obvious(values, width):
    return [max(values[i:i + width]) for i in range(len(values) - width + 1)]


if __name__ == "__main__":
    print(window_max([4, 2, 2, 1, 3], 3), obvious([4, 2, 2, 1, 3], 3))
