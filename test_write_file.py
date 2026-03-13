from functions.write_file import write_file

def main():
    result = write_file("calculator", "lorem.txt", "print('Hello, World!')")
    print ("Result from write_file for main.py:")
    print(result)
    print("\n-----------------\n")

    result = write_file("calculator", "../unauthorized.txt", "This should fail.")
    print ("Result from write_file for unauthorized path:")
    print(result)


if __name__ == "__main__":
    main()
