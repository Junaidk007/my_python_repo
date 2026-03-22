# In Python, a dictionary is a built-in data type used to store data in key-value pairs. 
# Each item in a dictionary has a key and a corresponding value. 
# Dictionaries are mutable (meaning they can be changed) and unordered, 
# which means they don’t keep the order of elements as you add them.

dict={
    "rahul":12,
    "raj":22,
    "harry":45,
    "riya":67
}
print(type(dict))
print(dict)
print(len(dict))
# METHODS IN DICTIONARY
print(len(dict))
# gives length of dictionary
print(dict.update({"junaid":67}))
# updates the dictionaru 
print(dict.pop("raj"))
# Removes the specified key and returns its value.
print(dict.get("junaid"))
# Returns the value for the given key
print(dict.keys())
# display keys of the ditionary
print(dict.values())
# display values of dictionary
print(dict.items())
# displaying the dictionary’s key-value pairs as tuples.+
print(dict.popitem())
# Removes and returns the last key-value pair as a tuple
print(dict.setdefault("james",25))
# Returns the value of the specified key. If the key does not exist, 
# it inserts the key with the default value and returns the default.
copied=dict.copy()
print(copied)
# Returns a shallow copy of the dictionary.
print(dict.clear())
# Removes all items from the dictionary.