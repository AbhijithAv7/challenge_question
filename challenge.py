sub1 = 78
sub2 = 85
sub3 = 92
sub4 = 74
sub5 = 88

totalmarks = sub1 + sub2 + sub3 + sub4 + sub5
print("Totalmarks =",totalmarks)

percentage = totalmarks/5
print('Percentage =',percentage)

if percentage >= 90 and percentage <= 100:
    print('GRADE A+')
elif percentage >= 80 and percentage <= 89:
    print('GRADE A')
elif percentage >= 70 and percentage <= 79:
    print('GRADE B')
elif percentage >= 60 and percentage <= 69:
    print('GRADE C')
elif percentage >= 50 and percentage <= 59:
    print('GRADE D')
else:
    print('GRADE F')


