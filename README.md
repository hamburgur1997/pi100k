# pi100k
Baby's First Esoteric Language

The (probably) first programming language that is made purely with digits of pi.
Memory in this language is stored in memory cells that default to 0. These cells can only store integers or floats.

For a wikipedia-esque display of the following information, visit https://esolangs.org/wiki/Pi100k

## Commands
Each "section" is separated by spaces, and the command changes based on the amount of digits in the section.
Here is a list of all commands(almost all commands are also reliant on the next section)

|Section 1|Section 2|Command|
|---|---|---|
|1|Target|Sets selected memory cell to Target|
|2|Value|Assigns Value to selected memory cell|
|3|NONE|Sets selected memory cell to value saved in currently selected memory cell|
|4|0|Adds value in selected cell and next memory cell and assigns the sum to the selected cell|
|4|1|Subtracts value in selected cell by next memory cell and assigns the difference to the selected cell|
|4|2|Multiplies value in selected cell by next memory cell and assigns the product to the selected cell|
|4|3|Divides value in selected cell by next memory cell and assigns the quotient to the selected cell|
|4|4|Modulos value in selected cell by next memory cell and assigns the result to the selected cell|
|5|Target|Copies value in current cell to Target cell|
|6|0|Outputs value stored in selected memory cell|
|6|1|Outputs character whose ASCII value corresponds to value stored in selected cell|
|7|0|Takes a user input as an integer and assigns it to currently selected cell|
|7|1|Takes a user input and stores the ASCII value in each cell from the current cell until the end of the input|
|8|0|Skips next command if the value in current memory cell is not equal to zero|
|8|1|Skips next command if the value in current memory cell is equal to zero|
|8|2|Skips next command if the value in current memory cell is greater than zero|
|8|3|Skips next command if the value in current memory cell is less than zero|
|9|Target|Jumps to Target section|

## Clarification
### Adding memory
Memory cells automatically add themselves in when referenced. For example, if you begin a program with <code>3.1 41592 ...</code> the program will not have memory cell 5. It will not even have memory cells 1-4, as on initialization there is only memory cell 0. The command will create memory cells 1-5 and sets the current memory cell to 5.

### Accessing cell 0
When accessing the first memory cell(cell 0), you need to create a section with 0 digits. To do this, simply press space twice to make the section. <code>3.1  ...</code>

### Receiving string input
When you take a string input with the command <code>3.141592 6 ...</code> it replaces values stored in the selected cell and every cell until the end of the string with the ASCII values of each character in the string. If you used this command at the beginning of the script and the user inputs "Hello", the memory would store [72, 101, 108, 108, 111]. This overwrites already stored values. If the memory stored [69, 42, 100, -1], the selected cell is 2(the third cell), the string input command is called, and the user inputs "Hello", the memory would then store [69, 42, 72, 101, 108, 108, 111].

### Command jumping
When jumping to another command with the command <code>3.14159265 35 ...</code> it jumps to a section. This example would jump to the  THIS CAN VERY EASILY CAUSE BREAKING IF AN ODD NUMBER IS JUMPED TO, as it jumps to section, not command. You could very easily accidentally jump to an argument of a command, for example if you assign 6 to the selected cell with <code>3.1 415926 ...</code> and you accidentally jump to section 1 with <code>3.14159265 3 ...</code> instead of section 0 with <code>3.14159265  ...</code> the program will next run <code>415926 ...</code> or the beginning of the output character command. BE VERY CAREFUL!!

## Example programs
### Cat
<pre>3.1 41 5 9 26 5 3 58 9793238 4 626433 8 3  2795  028 84197169 3 993751058 2097494459</pre>
This program:
1. Assigns 2 to currently selected cell
2. Set selected cell to 1
3. Assigns 1 to currently selected cell
4. Set selected cell to 2
5. Takes string input from user
6. Prints character equivalent to integer stored in current memory cell
7. Set selected cell to 0
8. Adds next cell to selected cell
9. Set selected cell to value stored in current cell
10. Skip next command if value in current cell is 0
11. Jump to command 6
