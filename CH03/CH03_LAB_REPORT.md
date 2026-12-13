# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output, including part of the call-stack trace.*

```text
# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output, including part of the call-stack trace.*

```text
----- Task 1: find_file -----
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
<- exiting: /root
/root/documents/taxes/2023.pdf

----- Task 2: count_files -----
9

----- Task 3: total_size -----
374

----- Task 4 (bonus): print_tree_with_depth -----
root
  readme.txt
  photo.jpg
  documents
    resume.docx
    cover_letter.docx
    taxes
      2022.pdf
      2023.pdf
  music
    song1.mp3
    song2.mp3
    playlists
      workout.m3u
  empty_folder

```

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**
   Recursion is when a function keeps calling itself until it gets to a point where it can stop. It is kind of like breaking the same problem down over and over until there is nothing else to do.

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**
   An empty folder is not really a problem. It just means there is nothing there to check. The program should just finish that part and keep going instead of acting like something went wrong.

3. **A folder nested 10,000 levels deep would crash your code. Why?**
   The function would keep calling itself again and again without finishing the earlier calls first. After too many calls build up, the program runs out of room to keep track of them and stops with an error.
