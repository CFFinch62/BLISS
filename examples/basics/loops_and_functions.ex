-- Loops and Functions Example
-- Demonstrates a user-defined function, a for loop, and a while loop

function factorial(integer n)
    atom result
    result = 1
    for i = 2 to n do
        result = result * i
    end for
    return result
end function

integer n
n = 1
while n <= 6 do
    printf(1, "%d! = %d\n", {n, factorial(n)})
    n = n + 1
end while

sequence fruits
fruits = {"apple", "banana", "cherry"}
for i = 1 to length(fruits) do
    printf(1, "fruit %d: %s\n", {i, fruits[i]})
end for
