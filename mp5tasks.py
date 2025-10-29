# -------------------- TASK 1: Create a Tuple --------------------
fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes")
print("-------------------- TASK 1: Create a Tuple --------------------")
print("Fruits Tuple:", fruits)

# -------------------- TASK 2: Indexing & Length --------------------
third_fruit = fruits[2]
print("-------------------- TASK 2: Indexing & Length ----------")
print("Third Fruit:", third_fruit)
print("Length of Third Fruit:", len(third_fruit))

# -------------------- TASK 3: Accessing Tuple Elements --------------------
numbers = (10, 20, 30, 40, 50)
print("-------------------- TASK 3: Accessing Tuple Elements --------------------")
print("First Element:", numbers[0])
print("Last Element:", numbers[-1])

# -------------------- TASK 4: Concatenation of Tuples --------------------
num_tuple = (1, 2, 3)
name_tuple = ("Alice", "Bob")
concat_tuple = num_tuple + name_tuple
print("-------------------- TASK 4: Concatenation of Tuples --------------------")
print("Concatenated Tuple:", concat_tuple)

# -------------------- TASK 5: Tuple Slicing --------------------
numbers_1_to_10 = tuple(range(1, 11))
slice_tuple = numbers_1_to_10[2:8]  # index 2 to 7
print("-------------------- TASK 5: Tuple Slicing --------------------")
print("Sliced Tuple:", slice_tuple)

# -------------------- TASK 6: Modifying a Tuple Indirectly --------------------
t = (1, 2, 3, 4)
temp_list = list(t)
temp_list[1] = 20
t = tuple(temp_list)
print("-------------------- TASK 6: Modifying a Tuple Indirectly --------------------")
print("Modified Tuple:", t)

# -------------------- TASK 7: Deleting a Tuple --------------------
del_tuple = (1, 2, 3)
del del_tuple
print("-------------------- TASK 7: Deleting a Tuple --------------------")
# print(del_tuple)  # This will raise an error if uncommented

# -------------------- TASK 8: Tuple Methods --------------------
repeated = (1, 2, 2, 3, 2, 4)
count_2 = repeated.count(2)
print("-------------------- TASK 8: Tuple Methods --------------------")
print("Number of times 2 appears:", count_2)

# -------------------- TASK 9: Tuple Built-In Functions --------------------
nums = (5, 10, 15, 20)
print(" -------------------- TASK 9: Tuple Built-In Functions --------------------")
print("Max:", max(nums))
print("Min:", min(nums))
print("Sum:", sum(nums))

# -------------------- TASK 10: Tuple vs List - Mutability Test --------------------
tup = (1, 2, 3)
lst = [1, 2, 3]
# tup[0] = 10  # Error: tuples are immutable
lst[0] = 10  # Works: lists are mutable
print("------------------- TASK 10: Tuple vs List - Mutability Test --------------------")
print("Modified List:", lst)

# -------------------- TASK 11: Check Element Exists in Tuple --------------------
print("------------------- TASK 11: Check Element Exists in Tuple --------------------")
check_num = 3
if check_num in nums:
    print(f"{check_num} exists in tuple.")
else:
    print(f"{check_num} does not exist in tuple.")

# -------------------- TASK 12: Unpacking a Tuple --------------------
print("------------------- TASK 12: Unpacking a Tuple -------------------")
colors = ("Red", "Blue", "Green", "Yellow")
c1, c2, c3, c4 = colors
print(c1, c2, c3, c4)

# -------------------- TASK 13: Iterate Over a Tuple --------------------
print("------------------ TASK 13: Iterate Over a Tuple --------------------")
names = ("Alice", "Bob", "Charlie")
for name in names:
    print(name.upper())

# -------------------- TASK 14: Create a list of 5 favorite movies --------------------
movies = ["Inception", "Avatar", "Titanic", "Interstellar", "Avengers"]
print("------------------- TASK 14: Create a list of 5 favorite movies -------------------")
print("Movies List:", movies)

# -------------------- TASK 15: Access 2nd and 4th elements --------------------
print("------------------- TASK 15: Access 2nd and 4th elements --------------------")
print("2nd Movie:", movies[1])
print("4th Movie:", movies[3])

# -------------------- TASK 16: Add three new items to fruits list --------------------
print("------------------- TASK 16: Add three new items to fruits list ------------------")
fruit_list = ["Apple", "Banana", "Mango"]
fruit_list.append("Orange")
fruit_list.append("Grapes")
fruit_list.insert(1, "Pineapple")
print("Updated Fruits List:", fruit_list)

# -------------------- TASK 17: Update value in a list --------------------
print("------------------- TASK 17: Update value in a list --------------------")
books = ["Math", "Science", "English"]
books[1] = "Physics"
print("Updated Books List:", books)

# -------------------- TASK 18: Remove specific item --------------------
print("----------------- TASK 18: Remove specific item -------------------")
books.remove("Math")
del books[0]  # Remove first item
print("Books after removal:", books)

# -------------------- TASK 19: Iterate and print even numbers --------------------
print("------------------ TASK 19: Iterate and print even numbers --------------------")
nums_list = [1, 2, 3, 4, 5, 6]
for n in nums_list:
    if n % 2 == 0:
        print("Even Number:", n)

# -------------------- TASK 20: Iterate names and print uppercase --------------------
print("----------------- TASK 20: Iterate names and print uppercase -------------------")
names_list = ["alice", "bob", "charlie"]
for n in names_list:
    print(n.upper())

# -------------------- TASK 21: Reverse a list using slicing --------------------
print("------------------- TASK 21: Reverse a list using slicing -------------------")
reversed_list = nums_list[::-1]
print("Reversed List:", reversed_list)

# -------------------- TASK 22: Nested List - Access Specific Marks --------------------
print("------------------ TASK 22: Nested List - Access Specific Marks ------------------")
students = [["Alice", 85], ["Bob", 90], ["Charlie", 78]]
print("Bob's Marks:", students[1][1])

# Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flattened = [num for sublist in nested for num in sublist]
print("Flattened List:", flattened)

# -------------------- TASK 23: Sort list ascending and descending --------------------
print("------------------ TASK 23: Sort list ascending and descending ------------------")
sort_nums = [5, 2, 8, 1, 9]
sort_nums.sort()
print("Ascending:", sort_nums)
sort_nums.sort(reverse=True)
print("Descending:", sort_nums)

# -------------------- TASK 24: Find max and min --------------------
print("------------------ TASK 24: Find max and min -------------------")
print("Max:", max(sort_nums))
print("Min:", min(sort_nums))

# -------------------- TASK 25: Remove duplicates from a list --------------------
print("------------------ TASK 25: Remove duplicates from a list -------------------")
dup_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = []
for item in dup_list:
    if item not in unique_list:
        unique_list.append(item)
print("List without duplicates:", unique_list)
