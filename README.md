# CIS261_Week10_Vibe

Run `python VIBE.py` to start the student records program. You can add students
using a string Student ID, first name, and last name, enter three test scores
from 0 to 100, and update any of the three scores later. View an individual
record or all records in a table with each test score, the average, and the
letter grade using this scale. Search for a student by exact name without
regard to letter case.
Select the class statistics option to see the highest average, lowest average,
and class average. Choose the save option to write all records to
`student_grades.txt` in pipe-delimited format
(`name|id|test1|test2|test3|average|grade`) in the program's current directory.
Records are loaded from that file when the program starts. Choose Exit or press
ESC and Enter to leave the program.

- A: 90 or higher
- B: 80 to below 90
- C: 70 to below 80
- D: 60 to below 70
- F: below 60

Changes are held in memory until you save them; unsaved changes are lost when
the program exits.