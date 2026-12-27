"""Practical 19: Bayes' theorem for a diagnostic test."""

def posterior(prior, like_d, like_not_d):
    evidence = like_d * prior + like_not_d * (1 - prior)
    return like_d * prior / evidence, evidence

if __name__ == "__main__":
    prior, sens, spec = 0.01, 0.90, 0.95
    post, ev = posterior(prior, sens, 1 - spec)
    neg, _ = posterior(prior, 1 - sens, spec)
    print(f"P(D)={prior}  P(+|D)={sens}  P(+|not D)={1-spec:.2f}")
    print(f"P(+)   = {ev:.4f}")
    print(f"P(D|+) = {post:.4f}")
    print(f"P(D|-) = {neg:.4f}")
