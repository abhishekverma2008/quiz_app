print("Hello! Welcome to the Quiz");
name=input("Enter your name:");
point=0;
permission=input("Do you want to play the quiz? (yes/no):").lower();
if(permission=="yes"):
    print("Let's start!"+name);
    q1=input("What is the output of bool(0)? :").lower();
    if(q1=="false"):
        print("You are correct\n +1");
        point=point+1;
    elif(q1==""):
        print("Unattempted question");
    else:
        print("Sorry! You are wrong\n -0.4");
        point=point-0.4;
    q2=input("What is the value of 2 + 6? :");
    if q2.isdigit():
        if(int(q2)==8):
            print("You are correct\n +1");
            point=point+1;
        elif(q2==""):
            print("Unattempted question");
        else:
            print("Sorry! You are wrong\n -0.4");
            point=point-0.4;
    else:
        print("you Entered a string instead of a numeric value");
    q3=input("What is the colour of the sky? :").lower();
    if(q3=="blue"):
        print("You are correct\n +1");
        point=point+1;
    elif(q3==""):
        print("Unattempted question");
    else:
        print("Sorry! You are wrong\n -0.4");
        point=point-0.4;
    q4=input("Which data type is immutable in Python? :").lower();
    if(q4=="Tuple"):
        print("You are correct\n +1");
        point=point+1;
    elif(q4==""):
        print("Unattempted question");
    else:
        print("Sorry! You are wrong\n -0.4");
        point=point-0.4;
    q5=input("Who developed Python? :").lower();
    if(q5=="Guido van Rossum"):
        print("You are correct\n +1");
        point=point+1;
    elif(q5==""):
        print("Unattempted question");
    else:
        print("Sorry! You are wrong\n -0.4");
        point=point-0.4;
    q6=input("Which keyword is used to define a function in Python? :").lower();
    if(q6=="def"):
        print("You are correct\n +1");
        point=point+1;
    elif(q6==""):
        print("Unattempted question");
    else:
        print("Sorry! You are wrong\n -0.4");
        point=point-0.4;
    q7=input("Which data structure stores key-value pairs? :").lower();
    if(q7=="dictionary"):
        print("You are correct\n +1");
        point=point+1;
    elif(q7==""):
        print("Unattempted question");
    else:
        print("Sorry! You are wrong\n -0.4");
        point=point-0.4;
    q8=input("What is the output of len('Python')? :");
    if q8.isdigit():
        if(int(q8)==6):
            print("You are correct\n +1");
            point=point+1;
        elif(q8==""):
            print("Unattempted question");
        else:
            print("Sorry! You are wrong\n -0.4");
            point=point-0.4;
    else:
        print("you Entered a string instead of numeric value");
    q9=input("Which keyword is used to import modules? :").lower();
    if(q9=="import"):
        print("You are correct\n +1");
        point=point+1;
    elif(q9==""):
        print("Unattempted question");
    else:
        print("Sorry! You are wrong\n -0.4");
        point=point-0.4;
    q10=input("What is the output of print(2 + 3 * 4)? :");
    if q10.isdigit():
        if(int(q10)==14):
            print("You are correct\n +1");
            point=point+1;
        elif(q10==""):
            print("Unattempted question");
        else:
            print("Sorry! You are wrong\n -0.4");
            point=point-0.4;
    else:
        print("you Entered a string instead of numeric value");

    if(point > 7 and point <= 10):
        print("Excellent")
    elif(point > 4 and point <= 7 ):
        print("Average");
    else:
        print("Bad");
    print("your score:",point);
    
elif(permission=="no"):
    print("quiz is terminated");
elif(permission==""):
    print("You didn't enter a response");
else:
    print("you entered wrong value");

print("Thank you")




# if(permission=="" or permission!="yes" or permission!="no"):
#     print("please enter only yes or no");