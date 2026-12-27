# Unit 5 Tutorials (worked answers)

## Tutorial 13: Learning types and preprocessing
| Problem | Type |
|---|---|
| Predict house price from past sales | Supervised (regression) |
| Detect spam from labelled mail | Supervised (classification) |
| Group customers by buying habits | Unsupervised (clustering) |
| Train a robot to walk using rewards | Reinforcement |

Preprocessing a dirty dataset: remove duplicates; fill or drop missing values; fix data types and inconsistent labels; handle outliers; encode categories; split into train and test; then scale using values learned from the training set only.

## Tutorial 14: Metrics
Example: TP=40, FN=10, FP=5, TN=45
- Accuracy = (40+45)/100 = 0.85
- Precision = 40/45 = 0.889
- Recall = 40/50 = 0.80
- F1 = 2PR/(P+R) = 0.842

## Tutorial 15: Ethics in facial recognition
Issue: bias. Error rates can be higher for some groups (for example by skin tone or gender), which can lead to wrong identification.
Mitigation: train on diverse data and audit error rates per group before and after deployment, with a human reviewing every match before action is taken.
