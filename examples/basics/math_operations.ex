-- Math Operations Example
-- Demonstrates atoms, sequences, and a few builtin math routines

atom a, b
sequence values

a = 17
b = 5

printf(1, "%d + %d = %d\n", {a, b, a + b})
printf(1, "%d - %d = %d\n", {a, b, a - b})
printf(1, "%d * %d = %d\n", {a, b, a * b})
printf(1, "%d / %d = %.4f\n", {a, b, a / b})
printf(1, "remainder(%d, %d) = %d\n", {a, b, remainder(a, b)})

values = {4, 9, 16, 25}
printf(1, "sqrt of %d = %g\n", {values[1], sqrt(values[1])})
printf(1, "sqrt of %d = %g\n", {values[2], sqrt(values[2])})

-- hexadecimal literal
printf(1, "#FF in decimal is %d\n", #FF)
