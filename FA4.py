num_std = int(input("Please enter the number of students: "))
num_sbj = int(input("Please enter the number of Subjects: "))

sum_class_avg = 0

for out_l in range(1, num_std + 1):
    print(f"\n student {out_l}: ")
    t_score = 0
    
    for in_l in range(1, num_sbj + 1):
            score = float(input(f"Please enter score {in_l}: "))
            t_score += score
        
    avg = t_score / num_sbj
    print(f"The average for the student is {avg:.2f}")
    
    sum_class_avg += avg
    
class_avg = sum_class_avg / num_std
print(f"\n The class average is {class_avg}")
