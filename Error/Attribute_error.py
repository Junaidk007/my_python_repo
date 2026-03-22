# In Python, an AttributeError occurs when you try to access an attribute or method (like a property or function) 
# that doesn’t exist for that particular object.

# Think of it as trying to use a feature that the object doesn’t have.

# Why it happens:
# The attribute or method you’re trying to access doesn’t exist on that object.
# You might have a typo in the attribute name.
# You’re trying to call a method that’s not available for that object type. 

List= 10
List.append(5)
print(List)

# Output: 
# AttributeError: 'int' object has no attribute 'append'