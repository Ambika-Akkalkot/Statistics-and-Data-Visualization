
from pathlib import Path
from itertools import product

import numpy as np
import matplotlib.pyplot as plt


# Create an output folder for generated graphs.
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def heading(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


def classical_probability():
    """Calculate classical probability for two coin tosses."""
    heading("PART 1A: CLASSICAL PROBABILITY")

    coin_space = list(product(("H", "T"), repeat=2))
    two_heads = [outcome for outcome in coin_space
                 if outcome.count("H") == 2]

    probability = len(two_heads) / len(coin_space)

    print("Sample Space:", coin_space)
    print("Favourable outcomes:", two_heads)
    print(f"P(2 Heads) = {len(two_heads)}/{len(coin_space)}")
    print(f"P(2 Heads) = {probability:.4f}")


def dice_addition_rule():
    """Verify the addition rule using a single die."""
    heading("PART 1A: DICE ADDITION RULE")

    dice = set(range(1, 7))

    A = {x for x in dice if x % 2 == 0}
    B = {x for x in dice if x > 3}
    intersection = A & B
    union = A | B

    p_a = len(A) / 6
    p_b = len(B) / 6
    p_intersection = len(intersection) / 6
    p_union = len(union) / 6

    print("A (Even numbers):", sorted(A))
    print("B (Numbers greater than 3):", sorted(B))
    print("A intersection B:", sorted(intersection))
    print("A union B:", sorted(union))
    print(f"P(A) = {p_a:.4f}")
    print(f"P(B) = {p_b:.4f}")
    print(f"P(A intersection B) = {p_intersection:.4f}")
    print(f"P(A union B) = {p_union:.4f}")

    calculated = p_a + p_b - p_intersection
    print(f"Addition rule = {p_a} + {p_b} - {p_intersection}")
    print(f"Calculated P(A union B) = {calculated:.4f}")
    print("Verification:", "Successful" if np.isclose(
        p_union, calculated) else "Failed")


def empirical_probability():
    """Estimate probability of Heads using repeated simulations."""
    heading("PART 1B: EMPIRICAL PROBABILITY")

    rng = np.random.default_rng(42)

    for trials in (10, 100, 1000, 10000):
        tosses = rng.binomial(1, 0.5, size=trials)
        print(
            f"Trials = {trials:>5}: "
            f"Estimated P(Heads) = {tosses.mean():.4f}"
        )


def bayes_theorem():
    """Apply Bayes theorem to the main experiment's medical test."""
    heading("PART 1C: BAYES' THEOREM - MEDICAL TEST")

    p_disease = 0.01
    p_positive_given_disease = 0.99
    p_positive_given_no_disease = 0.05

    p_positive = (
        p_positive_given_disease * p_disease
        + p_positive_given_no_disease * (1 - p_disease)
    )

    posterior = (
        p_positive_given_disease * p_disease
    ) / p_positive

    print(f"P(Disease) = {p_disease:.4f}")
    print(f"P(Positive | Disease) = {p_positive_given_disease:.4f}")
    print(f"P(Positive | No Disease) = {p_positive_given_no_disease:.4f}")
    print(f"P(Positive) = {p_positive:.4f}")
    print(f"P(Disease | Positive) = {posterior:.4f}")
    print(f"Posterior probability = {posterior * 100:.2f}%")


def practice_exercises():
    """Solve all eight exercises from the college lab notebook."""
    heading("PRACTICE EXERCISES - ALL 8 QUESTIONS")

    # Exercise 1: Three coin tosses
    print("\nEXERCISE 1: THREE COIN TOSSES")

    coin_space = list(product(("H", "T"), repeat=3))
    total = len(coin_space)

    print("Sample Space:", coin_space)

    events = {
        "Exactly 3 Heads": lambda x: x.count("H") == 3,
        "Exactly 2 Heads": lambda x: x.count("H") == 2,
        "At least 1 Head": lambda x: x.count("H") >= 1
    }

    for name, condition in events.items():
        favourable = sum(condition(x) for x in coin_space)
        print(f"P({name}) = {favourable}/{total} = "
              f"{favourable / total:.4f}")

    # Exercise 2: Single die
    print("\nEXERCISE 2: SINGLE DIE")

    die = range(1, 7)

    events = {
        "Even number": lambda x: x % 2 == 0,
        "Odd number": lambda x: x % 2 != 0,
        "Greater than 4": lambda x: x > 4,
        "Less than or equal to 3": lambda x: x <= 3
    }

    for name, condition in events.items():
        favourable = sum(condition(x) for x in die)
        print(f"P({name}) = {favourable}/6 = "
              f"{favourable / 6:.4f}")

    # Exercise 3: Two dice
    print("\nEXERCISE 3: TWO-DICE EXPERIMENT")

    two_dice = list(product(range(1, 7), repeat=2))
    total = len(two_dice)

    print(f"Total ordered outcomes = {total}")

    events = {
        "Sum is 7": lambda a, b: a + b == 7,
        "Sum greater than 8": lambda a, b: a + b > 8,
        "Both dice show the same number": lambda a, b: a == b,
        "At least one die shows 6": lambda a, b: a == 6 or b == 6
    }

    for name, condition in events.items():
        favourable = sum(condition(a, b) for a, b in two_dice)
        print(f"P({name}) = {favourable}/{total} = "
              f"{favourable / total:.4f}")

    # Exercise 4: Addition rule with dice
    print("\nEXERCISE 4: ADDITION RULE WITH DICE")

    A = {x for x in die if x % 2 == 0}
    B = {x for x in die if x > 3}

    p_a = len(A) / 6
    p_b = len(B) / 6
    p_intersection = len(A & B) / 6
    p_union = len(A | B) / 6

    print("A (Even):", sorted(A))
    print("B (Greater than 3):", sorted(B))
    print(f"P(A) = {p_a:.4f}")
    print(f"P(B) = {p_b:.4f}")
    print(f"P(A intersection B) = {p_intersection:.4f}")
    print(f"P(A union B) = {p_union:.4f}")

    result = p_a + p_b - p_intersection
    print(f"Using addition rule = {result:.4f}")
    print("Formula verified:", np.isclose(p_union, result))

    # Exercise 5: Law of Large Numbers
    print("\nEXERCISE 5: LAW OF LARGE NUMBERS")
    print("Simulates 10,000 fair coin tosses.")
    print("The cumulative probability graph is generated below.")

    # Exercise 6: Conditional probability
    print("\nEXERCISE 6: CONDITIONAL PROBABILITY WITH DICE")

    A = {x for x in die if x % 2 == 0}
    B = {x for x in die if x > 3}

    intersection = A & B
    p_a_given_b = len(intersection) / len(B)

    print("A (Even):", sorted(A))
    print("B (Greater than 3):", sorted(B))
    print("A intersection B:", sorted(intersection))
    print(f"P(A | B) = P(A intersection B) / P(B)")
    print(f"P(A | B) = {len(intersection)}/{len(B)}")
    print(f"P(A | B) = {p_a_given_b:.4f}")
    print("Manual verification: 2/3 = 0.6667")

    # Exercise 7: Bayes theorem medical test
    print("\nEXERCISE 7: BAYES' THEOREM - MEDICAL TEST")

    p_disease = 0.02
    sensitivity = 0.95
    false_positive = 0.04

    p_positive = (
        sensitivity * p_disease
        + false_positive * (1 - p_disease)
    )

    posterior = sensitivity * p_disease / p_positive

    print(f"P(Disease) = {p_disease:.2f}")
    print(f"Sensitivity = {sensitivity:.2f}")
    print(f"False positive rate = {false_positive:.2f}")
    print(f"P(Positive) = {p_positive:.4f}")
    print(f"P(Disease | Positive) = {posterior:.4f}")
    print(f"Answer = {posterior * 100:.2f}%")

    # Exercise 8: Email classification
    print("\nEXERCISE 8: EMAIL CLASSIFICATION")

    p_spam = 0.20
    p_offer_given_spam = 0.80
    p_offer_given_not_spam = 0.10

    p_offer = (
        p_offer_given_spam * p_spam
        + p_offer_given_not_spam * (1 - p_spam)
    )

    posterior = p_offer_given_spam * p_spam / p_offer

    print(f"P(Spam) = {p_spam:.2f}")
    print(f"P(Offer | Spam) = {p_offer_given_spam:.2f}")
    print(f"P(Offer | Not Spam) = {p_offer_given_not_spam:.2f}")
    print(f"P(Offer) = {p_offer:.4f}")
    print(f"P(Spam | Offer) = {posterior:.4f}")
    print(f"Answer = {posterior * 100:.2f}%")


def law_of_large_numbers():
    """Plot cumulative probability for 10,000 fair coin tosses."""
    heading("PART 2: LAW OF LARGE NUMBERS VISUALIZATION")

    rng = np.random.default_rng(42)
    number_of_trials = 10000

    tosses = rng.binomial(1, 0.5, size=number_of_trials)

    trial_numbers = np.arange(1, number_of_trials + 1)
    cumulative_probability = np.cumsum(tosses) / trial_numbers

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(
        trial_numbers,
        cumulative_probability,
        color="steelblue",
        linewidth=1,
        label="Empirical probability of Heads"
    )

    ax.axhline(
        0.5,
        color="red",
        linestyle="--",
        linewidth=2,
        label="Theoretical probability = 0.5"
    )

    ax.set_xscale("log")
    ax.set_ylim(0, 1)
    ax.set_title(
        "Empirical Probability Convergence "
        "(Law of Large Numbers)"
    )
    ax.set_xlabel("Number of Trials (log scale)")
    ax.set_ylabel("Cumulative Probability of Heads")
    ax.grid(True, alpha=0.3)
    ax.legend()

    fig.tight_layout()

    graph_path = OUTPUT_DIR / "law_of_large_numbers.png"
    fig.savefig(graph_path, dpi=300, bbox_inches="tight")

    print(f"Graph saved successfully: {graph_path}")
    print(f"Final empirical probability: "
          f"{cumulative_probability[-1]:.4f}")
    print("Theoretical probability: 0.5000")

    plt.show()
    plt.close(fig)


def main():
    """Execute the complete Probability and Bayes experiment."""
    print("\nSTATISTICS AND DATA VISUALIZATION")
    print("PROGRAM 1: PROBABILITY AND BAYES' THEOREM")

    classical_probability()
    dice_addition_rule()
    empirical_probability()
    bayes_theorem()
    practice_exercises()
    law_of_large_numbers()

    heading("PROGRAM COMPLETED SUCCESSFULLY")
    print("All main experiment sections and 8 exercises executed.")
    print("Check the outputs folder for the generated graph.")


if __name__ == "__main__":
    main()
