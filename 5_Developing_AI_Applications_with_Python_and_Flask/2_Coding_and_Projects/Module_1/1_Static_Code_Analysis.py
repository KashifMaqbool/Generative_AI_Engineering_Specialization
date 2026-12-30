'''
--------------------
Static Code Analysis
--------------------

Objectives:
-----------
After completing this exercise, we will be able to:
-->Install the pylint package
-->Run Static Code Analysis on a Python program
-->Check the compliance score of a Python program.
-->Fix common mistakes and improve the compliance score.

Install the pylint package
--------------------------
1. Open a new terminal.
2. At the terminal, run the following command to install pylint.
pip3 install pylint==2.11.1

Create a sample python file for static code analysis
----------------------------------------------------
Create a new file named sample1.py
'''


# # Define a function named 'add' that takes two arguments, 'number1' and 'number2'.
# def add(number1, number2):
#     # The function returns the sum of 'number1' and 'number2'.
#     return number1 + number2

# # Initialize the variable 'num1' with the value 4.
# num1 = 4

# # Initialize the variable 'num2' with the value 5.
# num2 = 5

# # Call the 'add' function with 'num1' and 'num2' as arguments and store the result in 'total'.
# total = add(num1, num2)

# # Print the result of adding 'num1' and 'num2' using the 'format' method to insert the values into the string.
# print("The sum of {} and {} is {}".format(num1, num2, total))


'''
Run pylint
-----------
--> Open a terminal
--> Run the below command
pylint sample1.py
Pylint goes through every line of code and gives you a list of all the non-compliant lines. Pylint gives you a compliance score (10 being maximum).

Correct the mistakes identified by pylint.
------------------------------------------
Based on the report given by pylint, changes were made to this code to address the following issues.
-->Missing module-level docstring (missing-module-docstring)
-->Missing function docstring (missing-function-docstring)
-->Invalid constant naming — module-level variables should follow UPPER_CASE naming convention (invalid-name)
-->Line too long — one of the comment lines exceeds the default 100-character limit (line-too-long)
-->Missing final newline at the end of the file (missing-final-newline)
-->Use of .format() where an f-string is preferred (consider-using-f-string)
Note on constant naming: 
"Pylint treats all variables defined at the module level (outside of functions or classes) as constants 
and expects them to follow UPPER_CASE naming. This applies even to variables that store the result of a function call, 
such as total. To satisfy pylint, either name them in UPPER_CASE (e.g., TOTAL) or add an inline # pylint: disable=invalid-name 
comment on that line."

Create a new file named sample2.py
'''


"""This module demonstrates a simple addition operation using a helper function."""

# Define a function named 'add' that takes two arguments, 'number1' and 'number2'.
# The purpose of this function is to add the two numbers and return the result.
def add(number1, number2):
    """Return the sum of number1 and number2."""
    # Return the sum of 'number1' and 'number2'.
    # This line computes the addition of the two input numbers and outputs the result.
    return number1 + number2

# Initialize the constant variable 'NUM1' with the value 4.
# Constants are usually written in uppercase letters to indicate that they should not be changed.
NUM1 = 4

# Initialize the constant variable 'NUM2' with the value 5.
# This variable will be used as the second input to the 'add' function.
NUM2 = 5

# Call the 'add' function with 'NUM1' and 'NUM2' as arguments.
# The result of this addition operation is stored in the variable 'TOTAL'.
TOTAL = add(NUM1, NUM2)

# Print a formatted string that displays the sum of 'NUM1' and 'NUM2'.
# An f-string is used to insert the values of 'NUM1', 'NUM2', and 'TOTAL' into the string.
print(f"The sum of {NUM1} and {NUM2} is {TOTAL}")


'''
Run pylint
-----------
--> Open a terminal
--> Run the below command
pylint sample2.py
This will give you the compliance score.
This time you should see the score improve significantly — aiming for a perfect 10.
'''


"""
Pylint Code Quality Guidelines

1. missing-module-docstring:
   Add a module docstring at the very beginning of the Python file,
   before any code. Use triple quotation marks to describe the
   module's purpose.

   Example:
       \"\"\"This module performs data analysis.\"\"\"

2. missing-function-docstring:
   Add a function docstring as the first statement inside each
   function definition. Use triple quotation marks to describe
   what the function does.

   Example:
       def add(number1, number2):
           \"\"\"Return the sum of number1 and number2.\"\"\"

3. invalid-name:
   Use UPPER_CASE naming for module-level variables, including
   variables that store computed results.

   Examples:
       num2 = 10   -> NUM2 = 10
       total = 20  -> TOTAL = 20

4. consider-using-f-string:
   Use f-strings instead of the str.format() method for string
   formatting. F-strings improve readability and are the modern
   preferred approach in Python.

   Example:
       print("Total is {}".format(total))

   Replace with:
       print(f"Total is {total}")

5. missing-final-newline:
   Ensure the Python file ends with a newline character.
   Press Enter once after the last line of code before saving
   the file.

6. line-too-long:
   Keep every line of code and comments within 100 characters.
   Split lengthy statements or comments across multiple lines
   to maintain readability and comply with Pylint standards.
"""