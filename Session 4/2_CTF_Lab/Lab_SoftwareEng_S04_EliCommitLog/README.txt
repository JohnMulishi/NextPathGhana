THE ELI COMMIT LOG -- Next Path Ghana, Build-Based CTF, Session 4
================================================================

WHAT IS IN THIS FOLDER

  eli-ledger/          a real git repository -- a working tree WITH
                       its .git folder, ready to explore
  Eli_Commit_Desk.html where you report your three numbers
  README.txt           this file


THE REPOSITORY

  eli-ledger/ is a small price ledger under version control. It has
  a `main` branch, one other branch, and a short history of commits.
  A tracked file, price.txt, holds a price that was raised more than
  once over the life of the repo. Every one of those old values is
  still in the history -- that is what version control is for.


HOW TO WORK IT

  Open a terminal in the eli-ledger folder (`cd eli-ledger`) and use
  git to answer three questions. Nothing to install beyond git
  itself. Report:

     1. how many commits are on the main branch
     2. how many branches this repository has
     3. the value price.txt held TWO commits back from the tip of
        main -- the old price, not the current one

  Commands you will want: `git log`, `git rev-list`, `git branch`,
  and `git show`. To read a file as it was at an earlier commit,
  `git show` takes a <commit>:<path>, and `main~2` means 'two
  commits back from the tip of main'.

  Open Eli_Commit_Desk.html by double-clicking it. It works offline
  and sends nothing anywhere. Put your three numbers in and press
  the button. All three right gives you the flag to submit on
  eval.nextpathghana.org.


ONE HONEST WARNING, FROM YOUR FACILITATOR

  This lab will let you finish and be wrong. Every command below
  runs without a single error and hands back a confident number --
  it is just the answer to a different question. Two in particular:

     * Question 3 is about the PAST. Opening price.txt now, or
       `git show main:price.txt`, gives the CURRENT price. The
       question asks what it USED to be, two commits back. The old
       value is not gone -- `git show main~2:price.txt` reads it.

     * `git branch` and `git branch -a` are not the same count.
       The -a form also lists remote-tracking refs, which are not
       this repo's own branches. For question 2, count what plain
       `git branch` shows.


Lab software by Nsesa Technologies Ltd -- nsesatech.com
