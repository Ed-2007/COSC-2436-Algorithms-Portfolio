# Lab Report — Chapter 2: Selection Sort

## Test Results

```
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']
```

The original list `[9, 1, 5]` stayed unchanged.

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**

   Imagine sorting your video games by how many hours you played them. You find the game with the fewest hours and put it first. Then you pick the game with the fewest hours left and put it next. You keep doing this until they are ordered from least played to most played.


2. **Your list gets twice as long. Does selection sort do twice the work, or more?**

   It does more than twice the work, about four times as much. My code has to pick out twice as many items, and it searches through a bigger list each time. Each pass has fewer items left, but the total work still grows like n².

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**

   Arrays make it easy to get an item by its position. My code uses positions to check values and remember where the smallest one is. A linked list would have to follow links to get to that position. Removing items from an array takes extra work, but looking them up is fast.