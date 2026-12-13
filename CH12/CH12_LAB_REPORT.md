# Lab Report — Chapter 12: K-Nearest Neighbors

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — the k comparison, the before/after normalization results, and your recommendation.*

```text
k=1 -> dog
k=3 -> cat
k=15 -> dog
Raw prediction: standard
Normalized prediction: premium
likes
4.666666666666667
4.666666666666667

```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   - It basically looks at the closest or most similar data to make a prediction. Kind of like guessing what someone might enjoy based on what their friends enjoy.

2. **Two classmates pick k = 1 and k = 15 on the same data and get diffe The person using k = 1 is only looking at one neighbor, which could be wrong, or right?**
    - The person using k = 15 is looking at too many neighbors, including ones that are not similar. Using k = 3 worked better in this lab.

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**
    - The movies someone watches and the ratings they give can be turned into numbers. Those numbers can be compared with other users who have similar interests to recommend movies they might like.
