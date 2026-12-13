# Lab Report — Chapter 1: Binary Search

*Complete both sections and commit this file with your code.*

## Test Results



```text
Sample linear search:
Index: 9
Steps: 10

Sample binary search:
Index: 9
Steps: 2

Book size results:
128 items: 7 measured steps, naive formula = 8
256 items: 8 measured steps, naive formula = 9
1024 items: 10 measured steps, naive formula = 11
2048 items: 11 measured steps, naive formula = 12

Linear vs. binary search:
10 items: linear = 10 steps, binary = 3 steps
100 items: linear = 100 steps, binary = 6 steps
1000 items: linear = 1000 steps, binary = 9 steps
10000 items: linear = 10000 steps, binary = 13 steps
100000 items: linear = 100000 steps, binary = 16 steps
1000000 items: linear = 1000000 steps, binary = 19 steps

Bonus:
1024 items: 10 steps
2048 items: 11 steps
The chart shows that linear search takes more steps as the lists gets bigger.Binary is faster because it cuts the list in half each time. Even with 1,000,000 items, the binary search only took 19 steps
```

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
   - Binary search is like guessing a price on The Price Is Right. You start somewhere in the middle, then use higher or lower hints to narrow down the choices until you find the right price. Each guess is one step in the search.

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   - Doubling the list only adds one step because binary search cuts the remaining list in half after every guess. That first extra guess reduces the doubled list back down to about the original size.

3. **Where does binary search show up in real software?**
   - Binary search can be used in software to find things in sorted lists, like usernames, products, contacts, or files.
