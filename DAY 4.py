register_number = input("Enter your Register Number: ")
D = int(register_number[-1])
print("Register Digit (D):", D)

n = int(input("Enter number of activity scores: "))

scores = []
for _ in range(n):
    scores.append(int(input("Enter activity score: ")))

low_risk = []
medium_risk = []
high_risk = []
critical_risk = []

valid_count = 0
ignored_count = 0

for score in scores:

    if score < 0:
        ignored_count = ignored_count + 1

    else:
        valid_count = valid_count + 1

        if score >= 100:
            critical_risk.append(score)

        elif score >= 61:
            high_risk.append(score)

        elif score >= 31:
            medium_risk.append(score)

        else:
            low_risk.append(score)

print("Before Personalized Filtering:")
print("Low Risk:", low_risk)
print("Medium Risk:", medium_risk)
print("High Risk:", high_risk)
print("Critical Risk:", critical_risk)

final_low = []
final_medium = []
final_high = []
final_critical = []

removed_due_to_personalization = 0

if D % 2 == 0:

    for item in low_risk:
        removed_due_to_personalization = removed_due_to_personalization + 1

    for item in medium_risk:
        final_medium.append(item)

    for item in high_risk:
        final_high.append(item)

    for item in critical_risk:
        final_critical.append(item)

else:

    for item in low_risk:
        final_low.append(item)

    for item in medium_risk:
        final_medium.append(item)

    for item in high_risk:
        final_high.append(item)

    for item in critical_risk:
        removed_due_to_personalization = removed_due_to_personalization + 1

print("After Personalized Filtering:")
print("Low Risk:", final_low)
print("Medium Risk:", final_medium)
print("High Risk:", final_high)
print("Critical Risk:", final_critical)

print("Total Valid Entries:", valid_count)
print("Ignored Entries:", ignored_count)
print("Removed Due to Personalization:", removed_due_to_personalization)
