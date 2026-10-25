def ninthRoot(x: float) -> float:
    guess = 1.0

    while True:
        nextGuess = guess - (guess**9 - x) / (9 * guess**8)

        if abs(nextGuess - guess) < 1e-10:
            return nextGuess

        guess = nextGuess