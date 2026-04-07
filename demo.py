
import sys

def main():
    print("hello world")
    print(sys.argv[1])

    a = int(sys.argv[2])

    assert a < 50 , "Invalid Number less than 50"

if __name__ == "__main__":
    main()
