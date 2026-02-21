
# This is a test file for the get_file_content function
from functions.get_file_content import get_file_content

# text = get_file_content("calculator", "lorem.txt")
# print(text)

# #Once the lorem ipsum test is passing, add the following test cases, printing their outputs:
test2 = get_file_content("calculator", "main.py")
print(test2)
test3 = get_file_content("calculator", "pkg/calculator.py")
print(test3)
test4 = get_file_content("calculator", "/bin/cat")
print(test4)
test5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(test5)

