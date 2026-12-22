
import ctypes


def main(iNo1, iNo2):

    Ans = 0
    data_No1 = ctypes.cast(iNo1, ctypes.py_object).value
    data_No2 = ctypes.cast(iNo2, ctypes.py_object).value

    Ans = data_No1 + data_No2

    return Ans


if __name__ == "__main__":

    No1 = int(input("Enter First Number:"))
    No2 = int(input("Enter Secound Number:"))
    id_No1 = id(No1)
    id_No2 = id(No2)

    iRet = main(id_No1, id_No2)
    print("Addition is:", iRet)
    