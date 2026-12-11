def calculate_average(score1, score2, score3):
    return (score1 + score2 + score3) / 3


grade1 = float(input("Enter the first score"))
grade2 = float(input("Enter the second score "))
grade3 = float(input("Enter the third score "))

average = calculate_average(grade1, grade2, grade3)

print("average:", average)

if average >= 10:
    print("The student is accepted")
else:
    print("The student is rejected")
