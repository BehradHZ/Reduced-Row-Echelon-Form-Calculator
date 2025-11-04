Matrix Row Reduction Calculator
A command-line tool in Python to perform matrix row reduction. It features both an automatic calculator for Echelon and Reduced Row Echelon Form (RREF) and a manual mode for step-by-step operations.

This tool uses Python's Fraction module to ensure all calculations are exact and avoid floating-point rounding errors.

On the startup, choose 1 to automatically form the Echelon and reduced Echelon of a matrix; or choose 2 to do manual row operations on the matrix.

In manual mode,
    Row Interchange: use ```rA<>rB``` to swap row #A and row #B (r1<>r2 (no spaces))
    Row Scaling:     use ```rA *= c to``` multiply every entry in the #A row by c (r1 *= 3/2)
    Row Replacement: use ```rA += cRB``` to add c times of row #B to row #A (r1 += -3/2r2)
    Auto Operation:  use ```auto``` to complete all of the steps automatically to reach Echelon and reduced Echelon fornm
                     use ```exit``` to quit

inspired by hamidb80
https://github.com/hamidb80/elementary-row-operations/
