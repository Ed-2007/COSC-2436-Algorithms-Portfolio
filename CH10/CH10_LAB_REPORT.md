# Lab Report — Chapter 10: Greedy Algorithms

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your scheduling result, both knapsack answers side by side, your set cover, and your subset counts.*

```Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]

Part 2: Greedy knapsack
[('stereo', 3000, 4)]
Total value: 3000

Part 2: Brute-force knapsack
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Total value: 3500

Difference: 500

Part 3: Stations chosen
['kone', 'ktwo', 'kthree', 'kfive']

Part 3: Subset counts
5 stations: 32
20 stations: 1048576
100 stations: 1267650600228229401496703205376
```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   - A greedy strategy is basically choosing what seems like the best option right now without looking at every other choice. For example, if you're shopping with a limited amount of money, you might buy the item you want most first. But later you might realize you could have bought more things if you chose differently.

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**
- The difference is how the choices affect the final result. With scheduling, picking the earliest ending class makes room for more classes. But with the knapsack, the most valuable item took up too much space, so we missed out on a better combination.

3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**
- The Huffman tree is exactly optimal. It keeps combining the two lowest-frequency nodes until the tree is finished. This method actually gives the best result instead of just getting close to it.
