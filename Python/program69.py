

#2 take one more exaple on sequential way to perform operation on digit's but not the good way or best way to solve the problem


class Program69:

    def main(self):

        # for now we just take hardcoded value 
        iNo = 7845      # just random number

        print(f"Number is {iNo}")       # 7845

        # just print the last digit of that number using mode operator %
        print(iNo % 10)             # 5

        #Now remove that last digit from the number 
        iNo = int(iNo / 10)             # 784

        print(f"Number is {iNo}")   # 784

        # Now this three step we will continue until remove all digit's from the number
        print(iNo % 10)             # 4
        
        #Now remove that last digit from the number 
        iNo = int(iNo / 10)              # 78

        print(f"Number is {iNo}")   # 78

        print(iNo % 10)             # 8
        
        #Now remove that last digit from the number 
        iNo = int(iNo / 10)              # 7

        print(f"Number is {iNo}")   # 7


        print(iNo % 10)             # 7

        #Now remove that last digit from the number 
        iNo = int(iNo / 10)              # 0

        print(f"Number is {iNo}")   # 0



if __name__ == "__main__":
    # creting the object of the class to call the main function from that class
    program = Program69()
    program.main()

# we have done one mistake here we need to explicitly define that after using division operator number should be integer so