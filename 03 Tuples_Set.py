                #Tuples
"""
# Lists are mutable but tuples are immutable. 
# Tuples are used to store multiple items in a single variable. 
# A tuple is a collection which is ordered and unchangeable. 
# Tuples are written with round brackets.
# Lists and Tuples are having the same behaviour except for the fact that tuples are immutable.
"""
empty_tuples = ()
empty_tuples1 = tuple()
tuples = ("apple", "banana", "cherry")
print(*tuples)
for i,item in enumerate(tuples):
    print(i,item)

""" 
 For anything that needs to access the values and looping through them and changes to it can't be done
 we can use tuples for such timings. Tuples are faster than lists because of their immutability.
 Tuples can be used as keys in dictionaries because of their immutability.
 """



                #Sets
"""
Order of elements in a set is not guaranteed. 
Sets are unordered collections of unique elements.
They are used to remove duplicate values from a list or any other collection.
"""
empty_set = set()
# empty_set1 = {} #This is not a set but a dictionary
set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "kiwi", "orange"}

#Methods of set
set1.add("date")
print("Difference:", set1.difference(set2))
print("Intersection:", set1.intersection(set2))
print("Union:", set1.union(set2))
print("Symmetric Difference:", set1.symmetric_difference(set2))
print("Is set1 a Subset:", set1.issubset(set2))

#This can be used in both lists and tuples plus strings as well
#But the sets are faster than the other two because of their unique elements and unordered nature.
#and sets are cut out generally for this purpose of checking for membership and removing duplicates.
#Sets are also mutable but they don't support indexing, slicing, or other sequence-like behavior.
print('Math' in set1 or 'Math' in set2)