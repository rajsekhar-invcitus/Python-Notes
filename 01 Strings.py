#String Formatting
message = f"Hello, {'Raj'.upper()}. Welcome!"#inside "" do not use " instead use '' for any other string else use variables.
#message = '{}, {}. Welcome!'.format("Hello", "Raj")
print(message)
#dir gives us all the functions have to manipulate this string on giving it a variable name.
print(dir(message))
#help(str) gives us all the functions have to manipulate this string on giving it with data type.
#print(help(str))
print(help(str.count))#no need of using () for checking a functions defination.