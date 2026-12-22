

# To Check the size of datatype which function we have in python

import sys

class Program56:

    def main(self):

        print("size of integer", sys.getsizeof(int()))
        print("size of float", sys.getsizeof(float()))
        print("size of dictionary", sys.getsizeof(dict()))
        print("size of String ", sys.getsizeof(str()))
        print("size of List", sys.getsizeof(list()))
        print("size of Tuple", sys.getsizeof(tuple()))
        print("size of Set", sys.getsizeof(set()))
        print("size of Byte", sys.getsizeof(bytes()))
        print("size of Bytearray", sys.getsizeof(bytearray()))


if __name__ == "__main__":
    program = Program56()
    sys.exit(program.main())
