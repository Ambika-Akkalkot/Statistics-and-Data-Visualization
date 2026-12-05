# Program 1: Probability and Bayes' Theorem

## Aim
To implement different probability concepts and Bayes' theorem using Python and visualize the Law of Large Numbers.

## Libraries Used
- NumPy
- Matplotlib
- itertools

## Work Completed

The program includes the following experiments:

1. **Classical Probability:** Calculated the probability of getting two heads when tossing two coins.
2. **Addition Rule:** Used dice outcomes to calculate the union and intersection of two events and verify the addition rule.
3. **Empirical Probability:** Estimated the probability of getting heads using 10, 100, 1,000 and 10,000 coin tosses.
4. **Bayes' Theorem:** Used a medical testing example to calculate the probability of a person having a disease given a positive test result.
5. **Practice Questions:** Solved eight problems covering coin tosses, single dice, two dice, addition rule, conditional probability, Bayes' theorem and email classification.
6. **Law of Large Numbers:** Simulated 10,000 coin tosses and plotted the cumulative probability.

## Case Studies
- **Medical Test:** Applied Bayes' theorem to find the probability of disease after receiving a positive test result.
- **Email Spam Classification:** Calculated the probability that an email is spam when it contains an offer.

## Graph Observation
The graph shows that the experimental probability fluctuates during the initial tosses but gradually approaches the theoretical probability of 0.5 as the number of tosses increases.

Final experimental probability: **0.4985**

## Output
All calculations are displayed in the terminal. The generated graph is saved at:

`outputs/law_of_large_numbers.png`

## Conclusion
The experiments helped demonstrate probability concepts and their practical applications. The graph verifies the Law of Large Numbers, showing that experimental probability approaches theoretical probability as the number of trials increases.

## How to Run

```bash
pip install numpy matplotlib
python probability_bayes.py
```