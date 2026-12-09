def normalize(weights):
    total = sum(weights)
    return [weight / total for weight in weights]


# Each row contains (Cavity, Catch, joint probability).
# Toothache is True in every row.
TOOTHACHE_ROWS = [
    (True, True, 0.108),
    (True, False, 0.012),
    (False, True, 0.016),
    (False, False, 0.064),
]


def cavity_given_toothache():
    cavity_weight = 0.0
    no_cavity_weight = 0.0

    for cavity, catch, probability in TOOTHACHE_ROWS:
        if cavity:
            cavity_weight += probability
        else:
            no_cavity_weight += probability

    return normalize([cavity_weight, no_cavity_weight])


if __name__ == "__main__":
    cavity, no_cavity = cavity_given_toothache()
    print(f"P(Cavity | Toothache) = {cavity:.2f}")
    print(f"P(No Cavity | Toothache) = {no_cavity:.2f}")