# Coding interview practice

My Python solutions to practice problems, organized by topic. The topics and chapter numbers follow *Cracking the Coding Interview*, 6th edition, by Gayle Laakmann McDowell.

Each file has the problem in my own words, my solution, its time and space complexity, and tests.

## Progress

Listed in the order I'm working through them.

| Week | Topic | Solved | Planned |
| --- | --- | --- | --- |
| 1 | [Big O notes and exercises](big_o) | – | – |
| 1 | [Arrays and strings](ch01_arrays_and_strings) | 0 | 9 |
| 2 | [Linked lists](ch02_linked_lists) | 0 | 8 |
| 2 | [Stacks and queues](ch03_stacks_and_queues) | 0 | 6 |
| 3 | [Trees and graphs](ch04_trees_and_graphs) | 0 | 12 |
| 4 | [Sorting and searching](ch10_sorting_and_searching) | 0 | 11 |
| 5 | [Recursion and dynamic programming](ch08_recursion_and_dynamic_programming) | 0 | 14 |
| 6 | [Bit manipulation](ch05_bit_manipulation) | 0 | 4 |
| 6 | [Databases](ch14_databases) | 0 | 3 |
| 6–7 | [Moderate problems](ch16_moderate) | 0 | 14 |
| 7–8 | [Hard problems](ch17_hard) | 0 | 6 |

## Run the tests

```sh
python3 -m pip install pytest
python3 -m pytest                            # everything
python3 -m pytest ch01_arrays_and_strings    # one topic
```

## Add a problem

1. Copy the template, naming the file `q`, the problem number and a short name:

   ```sh
   cp template.py ch01_arrays_and_strings/q01_short_name.py
   ```

2. Replace the example with your solution, its complexity and at least two edge cases.
3. Run `python3 -m pytest ch01_arrays_and_strings/q01_short_name.py`.
4. Update the count in the table above.

For database problems, keep the SQL in a string and test it against an in-memory `sqlite3` database.

Describe problems in your own words. Book text, book solutions and PDFs stay out of this repo.
