# Lab Report — Chapter 6: Breadth-First Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output for all three searches — reachable, distance, and full path.*

```text
True
True
2
['you', 'claire', 'thom', 'diego']
true
```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - Say you need a pencil. You ask your friends first. If nobody has one, you ask the people they know. The queue is the list of people waiting to be asked. You ask the first person on the list and add new people to the end.

2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**
   - Checking the first person adds the second person to the queue. Checking the second person adds the first person again. If neither has what you need, it keeps going back and forth forever. The searched set remembers who you already checked so you can skip them.

3. **Where does this show up in real software?**
   - A social media app can use BFS to find friends of friends for its “people you may know” suggestions. Each account is a point in the network, and friendships connect those points. It checks your friends first, then the people they know.
