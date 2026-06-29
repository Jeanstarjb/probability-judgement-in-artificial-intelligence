# Probability Judgement in Artificial Intelligence: Research Paper Implementation

This repository contains an implementation of concepts discussed in the research paper [Probability Judgement in Artificial Intelligence](https://arxiv.org/pdf/1304.3429v1) by Glenn Shafer. The paper explores two prominent theories of probability judgment: Bayesian theory and the Dempster-Shafer theory of belief functions. This repository provides Python/PyTorch-based implementations to illustrate and experiment with these theories in the context of artificial intelligence.

---

## Core Concepts

### Bayesian Theory
Bayesian probability is a framework for reasoning and decision-making under uncertainty. It relies on Bayes' theorem, which updates the probability of a hypothesis as more evidence or information becomes available. Bayesian theory has been widely adopted in expert systems and AI due to its rigorous mathematical foundation and ability to model uncertainty.

**Key Characteristics**:
- Probabilities represent degrees of belief.
- Requires prior probabilities and likelihood functions.
- Produces posterior probabilities after evidence is incorporated.

### Dempster-Shafer Theory (Belief Functions)
The Dempster-Shafer theory of belief functions generalizes Bayesian probability. Instead of assigning precise probabilities to events, it allows modeling of uncertainty through belief and plausibility measures. This approach is particularly useful when evidence is incomplete or ambiguous.

**Key Characteristics**:
- Belief measures represent the degree of support for a particular hypothesis.
- Plausibility measures represent the extent to which a hypothesis cannot be ruled out.
- Combines evidence using Dempster’s rule of combination.

---

## Repository Overview

This repository provides an implementation of the key ideas from the paper, demonstrating the differences and applications of Bayesian theory and belief functions in the context of AI systems. The implementation is designed to be modular and extensible for experimentation with probabilistic reasoning.

### File Structure
```
.
├── bayesian.py          # Implementation of Bayesian probability updates
├── belief_functions.py  # Implementation of belief and plausibility measures
├── examples/            # Example use cases and analysis
├── data/                # Example datasets for testing
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## Code Descriptions

### `bayesian.py`
This module implements the Bayesian framework. It includes functions to:
- Calculate prior probabilities.
- Update probabilities using Bayes' theorem based on observed evidence.
- Visualize posterior distributions.

### `belief_functions.py`
This module implements the Dempster-Shafer theory of belief functions. It includes:
- Functions to calculate belief and plausibility measures for a set of hypotheses.
- An implementation of Dempster's rule of combination for fusing evidence.
- Tools to handle uncertainty and conflicting evidence.

### `examples/`
This directory contains Python scripts demonstrating the practical application of both Bayesian and belief-function approaches:
- **bayesian_example.py**: An example showcasing Bayesian reasoning in a classification task.
- **belief_functions_example.py**: An example illustrating the use of belief functions in decision-making under ambiguity.

---

## Getting Started

### Prerequisites
Ensure Python 3.8+ is installed on your system. Install the required dependencies using:
```bash
pip install -r requirements.txt
```

### Running Examples
To run the Bayesian example:
```bash
python examples/bayesian_example.py
```

To run the belief functions example:
```bash
python examples/belief_functions_example.py
```

---

## Key Results
The implementation demonstrates:
1. How Bayesian probability updates beliefs as new evidence becomes available.
2. How belief functions provide a flexible alternative when evidence is incomplete or conflicting.
3. The practical implications of both approaches in artificial intelligence systems.

---

## References
1. Glenn Shafer, "Probability Judgement in Artificial Intelligence," [arXiv:1304.3429](https://arxiv.org/pdf/1304.3429v1).
2. Glenn Shafer, *A Mathematical Theory of Evidence*, 1976.

---

## Contribution
Contributions are welcome! Feel free to open issues or submit pull requests to enhance the implementation or add new examples.

---

## License
This repository is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.