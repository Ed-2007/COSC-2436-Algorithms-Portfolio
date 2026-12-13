# Lab Report — Chapter 4: Quicksort

*Complete both sections and commit this file with your code.*

# Lab Report — Chapter 4: Quicksort

## Test Results

```text
shape             strategy    result
------------------------------------------------
unsorted          first       0.001259 s
unsorted          random      0.001504 s
sorted            first       RecursionError
sorted            random      0.001351 s
reverse sorted    first       RecursionError
reverse sorted    random      0.001320 s
```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   Quicksort picks one number called the pivot. Then it puts smaller numbers on one side and bigger numbers on the other side. After that, it keeps doing the same thing with the smaller groups until the whole list is sorted.

2. **A random pivot usually avoids the worst case. Why does randomness help here?**
Randomness helps because it gives a better chance of picking a pivot somewhere in the middle instead of always picking a bad one. That can make the groups more even and help the sort finish faster.
3. **Where does sorting show up in software you actually use?**
I see sorting in things like my phone, shopping apps, and music apps. You can sort stuff by name, price, date, or popularity to find things easier.