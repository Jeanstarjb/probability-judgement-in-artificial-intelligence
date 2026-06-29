import numpy as np
import torch

class BayesianProbabilityJudgement:
    def __init__(self, prior):
        """
        Initialize Bayesian Probability Judgement with prior probabilities.
        :param prior: Dictionary of prior probabilities for each hypothesis.
        """
        self.prior = prior

    def update_belief(self, likelihood):
        """
        Update beliefs using Bayes' theorem.
        :param likelihood: Dictionary of likelihoods for each hypothesis given evidence.
        :return: Updated posterior probabilities.
        """
        posterior = {}
        evidence = sum(self.prior[hypothesis] * likelihood[hypothesis] for hypothesis in self.prior)
        for hypothesis in self.prior:
            posterior[hypothesis] = (self.prior[hypothesis] * likelihood[hypothesis]) / evidence
        self.prior = posterior
        return posterior


class DempsterShaferTheory:
    def __init__(self, frame_of_discernment):
        """
        Initialize Dempster-Shafer Theory with a frame of discernment.
        :param frame_of_discernment: List of all possible hypotheses.
        """
        self.frame_of_discernment = frame_of_discernment
        self.belief_functions = {}

    def set_belief_function(self, hypothesis, belief):
        """
        Set belief function for a hypothesis.
        :param hypothesis: Hypothesis to set belief for.
        :param belief: Belief value (between 0 and 1).
        """
        self.belief_functions[hypothesis] = belief

    def combine_evidence(self, new_evidence):
        """
        Combine evidence using Dempster's rule of combination.
        :param new_evidence: Dictionary of new evidence belief functions.
        :return: Combined belief functions.
        """
        combined_belief = {}
        for h1 in self.frame_of_discernment:
            combined_belief[h1] = 0
            for h2 in self.frame_of_discernment:
                if h1 == h2:
                    combined_belief[h1] += self.belief_functions.get(h1, 0) * new_evidence.get(h2, 0)

        normalization_factor = sum(combined_belief.values())
        if normalization_factor > 0:
            for hypothesis in combined_belief:
                combined_belief[hypothesis] /= normalization_factor

        self.belief_functions = combined_belief
        return combined_belief


if __name__ == '__main__':
    # Bayesian Probability Judgement Example
    print("Bayesian Probability Judgement Example:")
    prior = {'H1': 0.6, 'H2': 0.4}
    likelihood = {'H1': 0.7, 'H2': 0.2}
    bayesian = BayesianProbabilityJudgement(prior)
    posterior = bayesian.update_belief(likelihood)
    print("Posterior probabilities:", posterior)

    # Dempster-Shafer Theory Example
    print("\nDempster-Shafer Theory Example:")
    frame_of_discernment = ['H1', 'H2']
    ds = DempsterShaferTheory(frame_of_discernment)
    ds.set_belief_function('H1', 0.6)
    ds.set_belief_function('H2', 0.4)
    new_evidence = {'H1': 0.7, 'H2': 0.3}
    combined_belief = ds.combine_evidence(new_evidence)
    print("Combined belief functions:", combined_belief)