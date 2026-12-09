# pi100k
Baby's First Esoteric Language

The (probably) first programming language that is made purely with digits of pi.

Memory in this language is stored in memory cells that default to 0. These cells can only store integers or floats.
\[0, 0, 0\]
The above has 3 memory cells, which can be accessed at cell 0, cell 1 and cell 2 respectively.

Each "section" is separated by spaces, and the command changes based on the amount of digits in the section.
Here is a list of all commands(almost all commands are also reliant on the next section)

|Section 1|Section 2|Command|
|---|---|---|
|1|Target|Change selected memory cell|
|2|Value|Assign value to selected memory cell|
|3|NONE|Change selected memory cell to value stored in currently selected cell|
|4|0|Add value in selected cell and next memory cell and assign the sum to the selected cell|
|4|1|Subtract value in selected cell by next memory cell and assign the difference to the selected cell|
|4|2|Multiply value in selected cell by next memory cell and assign the product to the selected cell|
|4|3|Divide value in selected cell by next memory cell and assign the quotient to the selected cell|
|4|4|Modulo value in selected cell by next memory cell and assign the sum to the selected cell|
|5|Target|Copy value in selected memory cell and assign it to target memory cell|
|6|0|Outputs integer/float stored in selected memory cell|
|6|1|Outputs character whose ASCII value corresponds to integer stored in selected memory cell|
|7|0|Takes input as integer|
|7|1|Takes input and stores the ASCII value in each cell from the current cell until the end of the input|
|8|0|Skips next command if value in current memory cell is not equal to zero|
|8|1|Skips next command if value in current memory cell is equal to zero|
|8|2|Skips next command if value in current memory cell is greater than zero|
|8|3|Skips next command if value in current memory cell is less than zero|
|9|Target|Jumps to target command|
