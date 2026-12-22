

#let's use the loop to check all digit's from the number so we can appli the condition

class Program71:

    def main(self):

        # just take static number for now 
        iNo = 134405
        # Random number

        # want to perform iteration on this number using while loop
        while(iNo != 0):
            print(f"digit is: {iNo % 10}")
            iNo = int(iNo / 10)
            print(f"Number is: {iNo}")

        # in this loop we want to perform iteration untile the last number

if __name__ == "__main__":

    program = Program71()
    program.main()