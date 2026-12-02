nums = [1, 2, 3, 4, 5]

# Rule to remember :
# "for each item in this", use for
# "keep going until this happens", use while

"""For Loop"""
for num in nums:
    if num == 3:
        print("Found!")
        # break : breaks us out of the loop block
        continue # skips to the next iterations
    print(num , end = ", ")
for i in range(1, 10):
    print(i, end = ", ")


# Nested Loop
for num in nums:
    for letter in "abcdefghij":
        print(num , letter , end = " :: ")

"""While Looping :: Conditional Looping"""
# for: we know what we're going through
for mark in [78, 85, 92]:
    print(mark)

# while: we don't know how many tries it will take
password = ""
while password != "python123":
    password = "python123"

# for infinite looping
x = 0
while True:
    if x <= 10:
        print(x, sep=" ")
    x += 1    
    break
# usually when stuck in an infinite loop pressing ctrl + C exits or breaks it instantly
