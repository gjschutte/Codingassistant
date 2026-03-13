from functions.get_file_content import get_file_content

def main():
    result = get_file_content("calculator", "main.py")
    print ("Result from get_file_content for main.py:")
    print(result)
    print("\n-----------------\n")

    result = get_file_content("calculator", "pkg/calculator.py")
    print ("Result from get_file_content for pkg/calculator.py:")
    print(result) 

    result = get_file_content(".", "test.txt")
    print ("Result from get_file_content for test.txt:")
    print(result) 


if __name__ == "__main__":
    main()
