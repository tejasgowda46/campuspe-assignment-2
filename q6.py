# Program to calculate total, percentage, grade, and result

# Taking marks input for 5 subjects
marks = []
for i in range(1, 6):
    score = float(input(f"Enter marks for Subject {i} (out of 100): "))
    marks.append(score)

# Display marks in each subject
print("\nMarks in each subject:")
for i, score in enumerate(marks, start=1):
    print(f"Subject {i}: {score:.2f}")

# Calculate total and percentage
total_marks = sum(marks)
percentage = (total_marks / 500) * 100

# Determine grade based on percentage
if 90 <= percentage <= 100:
    grade = "A+ (Outstanding)"
elif 80 <= percentage < 90:
    grade = "A (Excellent)"
elif 70 <= percentage < 80:
    grade = "B (Good)"
elif 60 <= percentage < 70:
    grade = "C (Average)"
elif 50 <= percentage < 60:
    grade = "D (Pass)"
else:
    grade = "F (Fail)"

# Determine pass/fail (Pass only if all subjects >= 40)
if all(score >= 40 for score in marks):
    result = "Pass"
else:
    result = "Fail"

# Display results
print("\n=== RESULT SUMMARY ===")
print(f"Total Marks (out of 500): {total_marks:.2f}")
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")
print(f"Result: {result}")