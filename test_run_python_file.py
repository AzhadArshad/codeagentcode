# test_run_python_file.py

from functions.run_python_file import run_python_file

print("=== Test 1: Run main.py with no args ===")
result1 = run_python_file("calculator", "main.py")
print(result1, "\n")

print("=== Test 2: Run main.py with calculator args ['3 + 5'] ===")
result2 = run_python_file("calculator", "main.py", ["3 + 5"])
print(result2, "\n")

print("=== Test 3: Run tests.py ===")
result3 = run_python_file("calculator", "tests.py")
print(result3, "\n")

print("=== Test 4: Run file outside working directory ('../main.py') ===")
result4 = run_python_file("calculator", "../main.py")
print(result4, "\n")

print("=== Test 5: Run nonexistent.py ===")
result5 = run_python_file("calculator", "nonexistent.py")
print(result5, "\n")

print("=== Test 6: Run a non-Python file (lorem.txt) ===")
result6 = run_python_file("calculator", "lorem.txt")
print(result6, "\n")