from functions.get_files_info import get_files_info

def test():
    result = get_files_info("calculator", ".")
    print("Result for current directory:")
    print(result)

    result = get_files_info("calculator", "pkg")
    print("Result for pkg directory:")
    print(result)

    result = get_files_info("calculator", "/bin")
    print("Result for /bin directory (should be error):")
    print(result)

    result = get_files_info("calculator", "../")
    print("Result for parent directory (should be error):")
    print(result)

if __name__ == "__main__":
    test()
    