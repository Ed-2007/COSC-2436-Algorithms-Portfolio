# Lab Report — Chapter 5: Hash Tables

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your cache hit/miss output and your collision comparison.*

```text
MISS: /home
Contents of /home
MISS: /about
Contents of /about
HIT: /home
Contents of /home
MISS: /contact
Contents of /contact
HIT: /about
Contents of /about
HIT: /home
Contents of /home

Bad hash -> collisions: 5 longest chain: 5
Simple hash -> collisions: 4 longest chain: 4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   - A hash table is a way to store information so the computer can find it faster later. It uses a key, like a name, and the hash function decides where that information should go. If two different keys end up in the same place, that causes a collision.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
   - It can get slower when too many keys end up in the same spot. If that happens, the program has to look through more items before it finds the one it wants. This can happen if the hash function does a bad job spreading the keys out or if too many things are being stored in the table.

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
   - I have seen caching in apps like Instagram and TikTok. Sometimes when I go back to a page or video I already looked at, it loads almost instantly instead of starting over. The app saved some of that information already, which is similar to how the page cache in this lab saves data so it does not have to fetch it again.
