"""                  Listing Slicing                   """
my_list = [0 , 1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9]
#          0   1   2   3   4   5   6   7   8   9
#         -10 -9  -8  -7  -6  -5  -4  -3  -2  -1
# list/string_name[start:stop:step]
# positive indexing begins from 0 from the very start
# negative indexing begins from -1 from the end
# during negative indexing the start and stop values are reversed


# For Example : 

print(my_list[-9 : -2 : 2] )
# [3, 5, 7]
print(my_list[1 : -2 : 2] )

#reverse slicing
print(my_list[-1 : 2 : -1] )
print(my_list[ :  : -1] )



"""                  String Slicing                   """
sample_url = "https://www.geeksforgeeks.org/"
#reverse slicing
print(sample_url[::-1] )

#get the top level domain name
print(sample_url[-4 : ] )

#get the url without the http://
print(sample_url[8 :] )

# print the url without the the http:// and the top level domain name
print(sample_url[8 : -4] )