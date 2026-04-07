
import sys



def main():

    n1 = sys.argv[1]
    n2 = sys.argv[2]
    n3 = sys.argv[3]
    n4 = sys.argv[4]

    assert n1.isdigit() , f"{n1} is not a digit"
    assert n2.isdigit() , f"{n2} is not a digit"
    assert n3.isdigit() , f"{n3} is not a digit"
    assert n4.isdigit() , f"{n4} is not a digit"


if __name__ == "__main__":
    main()
