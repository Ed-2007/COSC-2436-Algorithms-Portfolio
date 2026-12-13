# Lab Report — Chapter 7: Trees and Huffman Coding

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your BFS and DFS orders, your encode/decode round trip, and your bit counts.*

```text
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css

DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css

Encoded bitstring:
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100

Decoded text:
huffman coding builds trees from frequencies

Round trip matches original:
True

Fixed-width bit count:
352

Compressed bit count:
179

```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   BFS is like checking each floor of a building before going to the next floor. DFS is like going all the way down one hallway, then coming back to check another one.

2. **Why do frequent letters get shorter codes? Use your own code table.**
The less common letters get combined first, so common letters end up with shorter codes. In my code, e shows up 5 times and gets 011, while h only shows up once and gets 111100. This helps the text use fewer bits.
3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**
No letters code is the start of another letters code. When the decoder reaches a leaf, it knows it finished a letter. Then it goes back to the root to read the next one.