# Advent of Code 2026

For the ninth time I tried to find out how far I could make it in [Advent of Code](https://adventofcode.com/2025/). Results for previous editions:
* 2018: 9 days
* 2019: 13 days
* [2020](https://github.com/Leftfish/Advent-of-Code-2020): 25 days for the first time!
* [2021](https://github.com/Leftfish/Advent-of-Code-2021): 25 days for the second time!
* [2022](https://github.com/Leftfish/Advent-of-Code-2022): 25 days for the third time!
* [2023](https://github.com/Leftfish/Advent-of-Code-2023): 25 days for the fourth time!
* [2024](https://github.com/Leftfish/Advent-of-Code-2024): 25 days for the fifth time!
* [2025](https://github.com/Leftfish/Advent-of-Code-2025): it was shorter, so just 12 days, but finished for the sixth time!

And here we go again.

Self-imposed rules for LLM usage:
1) The use of AI is limited but not excluded.
2) AI inline autocomplete is DISABLED.
3) AI may be used as a rubber duck or turbocharged Stack Overflow/wikipedia to look up for algorithms etc.
4) AI may not be used to solve the entire task.
5) AI may not be used before honest attempts to solve the task without external information (i.e., before running into a brick wall). If in the previous years I would have given up and looked up how others solve it, I can instead try to use an LLM to get to a solution.
6) AI may be used more freely to improve the solution after getting a star, if that amounts to me learning something new.
7) AI-generated code must be re-written to understand what each line does, so no blatant copy-pasting.

I needed additional test cases provided by AoC redditors to get over the hump on Day 4 (part 1). Without the Reddit community, I would not have made it through the puzzles requiring solving systems of linear equations (Day 7 part 2) or manipulating triangular numbers (Day 8 part 2).

Things I **L**earned, **R**evised or **I**mproved at in 2026, as well as AI usage log (**H** when it helped get at least one star, **U** when I used it to upgrade the solution after getting the stars without AI, **N** when no AI tools were used):

* [Day 1 Python](01/d01.py) **N** : heapq.nlargest and heapq.smallest (**L**), Counter.most_common() (**L**)
* [Day 2 Python](02/d02.py) **N** : modulo (**R**), sorting with a custom key (**R**)
* [Day 3 Python](03/d03.py) **U** (LLM used to refactor by simplifying square de-duplication): finding diagonal squares on a 2D grid (**L**)
* [Day 4 Python](04/d04.py) **N** : modulo (**R**), that you do not have to generate everything that you count (**R**)
* [Day 5 Python](05/d05.py) **N** : iterative DFS (**R**)
* [Day 6 Python](06/d06.py) **N** : iterative BFS (**R**), numpy in-built array rotations and flips (**R**)
* [Day 7 Python](07/d07.py) **H** (LLM used to understand how to turn the input into proper matrices that can be fed into numpy.linalg): recursion (**R**) for part 1 that I did myself, linear equations (**L**) for part 2 which, another time, was WAY above my weight category
* [Day 8 Python](08/d08.py) **N** : that you don't have to generate everything that you count (**R**), triangular numbers (**I**), but I really needed help with this one. Noticing that triangular numbers are the key was one thing. Figuring out how to use them to get the solution was a completely different story. I decided to commit [my notes](08/notes) as a memento.
* [Day 9 Python](09/d09.py) **H** (LLM used to fix a silly implementation mistake): representing 2D grids as dictionaries (**R**); part 2 not done