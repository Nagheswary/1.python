class MultiFunctions():

    #list out the items in the list
    def Subfields():
        SubfieldsInAI=["Machine Learning","Neural Networks","Vision ","Robotics","Speech Processing","Natural Language Processing"]
        print("Sub-fields in AI are:")
        for name in SubfieldsInAI:
            print(name)

            
    # Create a function that checks whether the given number is Odd or Even
    def OddEven():
        num=int(input("Enter a number:"))
        if(num%2==0):
            print(num,"is even number")
        else:
            print(num,"is odd number")


    # Create a function that tells elegibility of marriage for male and female according to their age limit like 21 for male and 18 for female
    def ElegiblityForMarriage():
        gender=input("Enter Gender: ")
        age=int(input("Enter Age:"))
        if (gender=="male"):
            if(age>=21):
                print("Eligible")
            else:
                print("Not Eligble")
        else:
            if(age>=18):
                print("Eligble")
            else:
                print("Not Eligble")


   # calculate the percentage of your 10th mark
    def FindPercent():
        sub1=int(input("Subject1:"))
        sub2=int(input("Subject2:"))
        sub3=int(input("Subject3:"))
        sub4=int(input("Subject4:"))
        sub5=int(input("Subject5:"))
        total=sub1+sub2+sub3+sub4+sub5
        percent=(total/500)*100
        print("Total:",total)
        print("Percentage:",percent)

    #print area and perimeter of triangle using class and functions
    def triangle():
        
        height=int(input("Height:"))
        breadth=int(input("Breadth:"))
        area=(height*breadth)/2
        print("Area=",area)
        height1=int(input("Height1:"))
        height2=int(input("Height2:"))
        breadth=int(input("Breadth:"))
        perimeter=height1+height2+breadth
        print("Perimeter=",perimeter)
        
