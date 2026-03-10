from functions.get_file_content import get_file_content

#Test 
result = get_file_content("calculator", "lorem.txt")
print(f"Length: {len(result)}")
print(f"Ends with truncation message: {result.endswith('truncated at 10000 characters')}")

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))