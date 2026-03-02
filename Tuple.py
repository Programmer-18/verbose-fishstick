# Empty tuple
my_tuple = ()
print(my_tuple)

# Tuple with integers
my_tuple = (1, 2, 3)
print(my_tuple)

# Tuple with mixed data types
my_tuple = (1, "Hello", 3.4)
print(my_tuple)

# nested tuple
my_tuple = ("mouse", [8, 4, 6], (1, 2, 3))
print(my_tuple)

# Accessing tuple elements using indexing
my_tuple = ('p', 'e', 'r', 'm', 'i', 't')
print(my_tuple[0])   # Output: p
print(my_tuple[5])   # Output: t

# nested tuple
n_tuple = ("mouse", [8, 4, 6], (1, 2, 3))

# nested tuple indexing
print(n_tuple[0][3])    # Output: s
print(n_tuple[1][1])    # Output: 4

# Slicing
print("Sliced :", my_tuple[1:4])    # Output: ('e', 'r', 'm')

# Iterating through a tuple
for letter in my_tuple:
    print("Hello", letter)