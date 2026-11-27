*Number Report*



*This beginner Python program asks how many integers you want to enter, reads them one at a time, and prints their sum, even and odd counts, largest value, and smallest value.*



*## Run the program*



*With Python 3 installed, open a terminal in the folder containing `loops\_practice.py` and run:*



*```sh*

*loops\_practice.py*

*```*



*Enter a count of at least 1, then enter one integer at each prompt. Negative integers and zero are accepted. A count of zero or less displays a message and ends the program. The program expects integer input.*



*## Example*



*For a count of 5 and the numbers `4`, `-3`, `7`, `0`, and `2`, the program prints:*



*```text*

*Final report*

*Sum: 10*

*Even numbers: 3*

*Odd numbers: 2*

*Largest number: 7*

*Smallest number: -3*

*```*



*## How it works*



*- The `for` loop runs once for each number requested.*

*- The accumulator `total` starts at zero and adds each number to the running sum.*

*- An `if-else` checks `number % 2`. A remainder of zero increases `even\_count`. Any other remainder increases `odd\_count`.*

*- The first number sets both `largest` and `smallest`. The loop compares each later number with those values and updates them when needed.*

*- After the loop ends, the program prints the report.*

