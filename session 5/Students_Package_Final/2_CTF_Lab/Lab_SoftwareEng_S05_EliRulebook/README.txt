THE ELI RULEBOOK -- Next Path Ghana, Build-Based CTF, Session 5
================================================================

WHAT IS IN THIS FOLDER

  readings.csv             an ordered list of 40 daily meter readings
                           (two columns: day, reading -- already in
                           day order)
  RULEBOOK.txt             the exact algorithm to run over the readings
  Eli_Rulebook_Desk.html   where you report your three numbers
  README.txt               this file


WHAT YOU ARE DOING

  Write a small program, in ANY language you like -- Python, JavaScript,
  a spreadsheet formula, even by hand if you are patient. Read the 40
  readings into an array, walk them in order with a loop, and apply the
  RULEBOOK's if/else to each one. Then report the three numbers it asks
  for. Nothing to install: the rulebook is the same logic in every
  language.

  The three numbers to report:

     1. the final running total (starting from 0)
     2. how many readings took the IF branch (50 or more)
     3. how many readings took the ELSE branch (under 50)

  Open Eli_Rulebook_Desk.html by double-clicking it. It works offline
  and sends nothing anywhere. Put your three numbers in and press the
  button. All three right gives you the flag to submit on
  eval.nextpathghana.org.


ONE HONEST WARNING, FROM YOUR FACILITATOR

  This lab will let you finish and be wrong. A program with a subtly
  wrong loop or a flipped comparison does NOT crash -- it runs happily
  and prints a confident number that is simply wrong. Nothing turns
  red. Watch for these, because every one of them still 'works':

     * Off by one. If your loop starts at the second reading, or stops
       one short of the last, you quietly process 39 readings, not 40.
       The program never notices.

     * >= versus >. The rulebook says 50 OR MORE. A reading of exactly
       50 is a HIGH reading. Writing > 50 instead of >= 50 silently
       sends every 50 to the wrong branch.

     * Forgetting the else. If you add every reading instead of only
       the high ones, you get a bigger total that answers a different
       question.

     * Starting the total at the first reading instead of 0. The
       running total starts at 0. Only the loop should add to it.


Lab software by Nsesa Technologies Ltd -- nsesatech.com
