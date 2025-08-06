i = 1  # initialise

# iterate loop till i is less than or equal to 5
while i <= 5:
    j = 1
    while j <= 10:  # loop will iterate 10 times
        print(j, end=" ")
        j = j + 1  # increment of columns
    print()  # move to the next line after inner loop ends
    i = i + 1  # increment in rows