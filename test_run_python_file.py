from functions.run_python_file import run_python_file

def main():
    result = run_python_file("calculator", "main.py")
    print ("Result from run_python_file for main.py:")
    print(result)
    print("\n-----------------\n")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print ("Result from run_python_file for main.py with args 3 + 5:")
    print(result)
    print("\n-----------------\n")

    result = run_python_file("calculator", "tests.py")
    print ("Result from run_python_file for tests.py:")
    print(result)
    print("\n-----------------\n")

    result = run_python_file("calculator", "../main.py")
    print ("Result from run_python_file for ../main.py (outside working directory):")
    print(result)
    print("\n-----------------\n")

    result = run_python_file("calculator", "non_existent.py")
    print ("Result from run_python_file for non_existent.py (file does not exist):")
    print(result)
    print("\n-----------------\n")

    result = run_python_file("calculator", "lorem.txt")
    print ("Result from run_python_file for lorem.txt (not a Python file):")
    print(result)
    print("\n-----------------\n")

if __name__ == "__main__":
    main()
