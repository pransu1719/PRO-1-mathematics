# =====================================================
#          EXPECTATION DECIDER PROJECT
# =====================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from math import comb

print("=" * 55)
print("          EXPECTATION DECIDER PROJECT")
print("=" * 55)

# =====================================================
# 1. DATASET INFORMATION
# =====================================================

print("\n1. DATASET INFORMATION")
print("-" * 40)

file_path = Path(__file__).with_name(
    "expectation_decider_dataset_1000_students.csv"
)

df = pd.read_csv(file_path)

print("Total Students:", len(df))
print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
df.info()

# =====================================================
# 2. DATA CLEANING
# =====================================================

print("\n2. DATA CLEANING")
print("-" * 40)

df = df.dropna().copy()

df["final_exam_pass"] = (
    df["final_exam_pass"].astype(str).str.strip().str.title()
)

df = df[df["final_exam_pass"].isin(["Pass", "Fail"])].copy()

print("Clean Dataset Rows:", len(df))
print("\nMissing Values:")
print(df.isnull().sum())

df["pass_status"] = df["final_exam_pass"] == "Pass"

# =====================================================
# 3. BASIC PROBABILITY
# =====================================================

print("\n3. BASIC PROBABILITY")
print("-" * 40)

total_students = len(df)

pass_students = int(df["pass_status"].sum())
fail_students = total_students - pass_students

p_pass = pass_students / total_students
p_fail = fail_students / total_students

print("Total Students:", total_students)
print("Students Passed:", pass_students)
print("Students Failed:", fail_students)

print("Probability of Passing:", round(p_pass, 3))
print("Probability of Failing:", round(p_fail, 3))
print("Verification:", p_pass + p_fail)

# =====================================================
# 4. EMPIRICAL PROBABILITY
# =====================================================

print("\n4. EMPIRICAL PROBABILITY")
print("-" * 40)

empirical_probability = pass_students / total_students

print(
    "Empirical Probability of Passing:",
    round(empirical_probability, 3)
)

# =====================================================
# 5. HYPERGEOMETRIC DISTRIBUTION
# =====================================================

print("\n5. HYPERGEOMETRIC DISTRIBUTION")
print("-" * 40)

N = total_students
K = pass_students
n = min(10, N)

expected_value = n * K / N

print("Population Size:", N)
print("Successful Students:", K)
print("Sample Size:", n)
print("Expected Number of Pass Students:", expected_value)

probabilities = []

for x in range(n + 1):

    probability = (
        comb(K, x) * comb(N - K, n - x)
    ) / comb(N, n)

    probabilities.append(probability)

print("\nProbability Distribution:")

for x, probability in enumerate(probabilities):
    print(f"P(X={x}) = {probability:.4f}")

# =====================================================
# 6. VENN DIAGRAM
# =====================================================

print("\n6. VENN DIAGRAM")
print("-" * 40)

high_study = df["study_hours"] >= df["study_hours"].median()

A = df["pass_status"]
B = high_study

intersection = int((A & B).sum())

print("Passed Students:", int(A.sum()))
print("High Study Students:", int(B.sum()))
print("Both Passed and High Study:", intersection)

plt.figure(figsize=(7, 5))

plt.gca().add_patch(
    plt.Circle((0.4, 0.5), 0.25, color="skyblue", alpha=0.5)
)

plt.gca().add_patch(
    plt.Circle((0.6, 0.5), 0.25, color="orange", alpha=0.5)
)

plt.text(0.28, 0.5, "Passed", ha="center")
plt.text(0.72, 0.5, "High Study", ha="center")
plt.text(0.5, 0.5, "Both", ha="center")

plt.title("Venn Diagram: Pass and High Study")
plt.axis("equal")
plt.axis("off")
plt.tight_layout()

# =====================================================
# 7. CONDITIONAL PROBABILITY
# =====================================================

print("\n7. CONDITIONAL PROBABILITY")
print("-" * 40)

p_pass_given_high = intersection / B.sum() if B.sum() else 0

print(
    "Probability of Passing Given High Study:",
    round(p_pass_given_high, 4)
)

# =====================================================
# 8. INDEPENDENCE OF EVENTS
# =====================================================

print("\n8. INDEPENDENCE OF EVENTS")
print("-" * 40)

p_A = A.mean()
p_B = B.mean()
p_intersection = intersection / total_students

independent_value = p_A * p_B

print("P(A):", round(p_A, 4))
print("P(B):", round(p_B, 4))
print("P(A and B):", round(p_intersection, 4))
print("P(A) * P(B):", round(independent_value, 4))

if np.isclose(p_intersection, independent_value):
    print("Events are Independent")
else:
    print("Events are Dependent")

# =====================================================
# 9. BAYES' THEOREM
# =====================================================

print("\n9. BAYES' THEOREM")
print("-" * 40)

p_high_given_pass = 0.70
p_high_given_fail = 0.40
p_high = 0.60

p_pass_bayes = (
    p_high - p_high_given_fail
) / (
    p_high_given_pass - p_high_given_fail
)

p_pass_given_high_bayes = (
    p_high_given_pass * p_pass_bayes
) / p_high

print("Probability of Passing:", round(p_pass_bayes, 4))

print(
    "Probability of Passing Given High Study:",
    round(p_pass_given_high_bayes, 4)
)

# =====================================================
# 10. DESCRIPTIVE STATISTICS
# =====================================================

print("\n10. DESCRIPTIVE STATISTICS")
print("-" * 40)

print(
    df[
        [
            "study_hours",
            "attendance",
            "previous_test_score"
        ]
    ].describe()
)

# =====================================================
# 11. DATA VISUALIZATION - FIVE GRAPHS
# =====================================================

print("\n11. DATA VISUALIZATION")
print("-" * 40)

fig, axes = plt.subplots(2, 3, figsize=(15, 9))

# Graph 1: Pass and Fail Students

axes[0, 0].bar(
    ["Passed", "Failed"],
    [pass_students, fail_students]
)

axes[0, 0].set_title("Pass and Fail Students")
axes[0, 0].set_xlabel("Result")
axes[0, 0].set_ylabel("Number of Students")

# Graph 2: Study Hours Distribution

axes[0, 1].hist(
    df["study_hours"],
    bins=10,
    edgecolor="black"
)

axes[0, 1].set_title("Study Hours Distribution")
axes[0, 1].set_xlabel("Study Hours")
axes[0, 1].set_ylabel("Number of Students")

# Graph 3: Attendance Distribution

axes[0, 2].hist(
    df["attendance"],
    bins=10,
    edgecolor="black"
)

axes[0, 2].set_title("Attendance Distribution")
axes[0, 2].set_xlabel("Attendance")
axes[0, 2].set_ylabel("Number of Students")

# Graph 4: Study Hours vs Previous Test Score

axes[1, 0].scatter(
    df["study_hours"],
    df["previous_test_score"]
)

axes[1, 0].set_title("Study Hours vs Previous Test Score")
axes[1, 0].set_xlabel("Study Hours")
axes[1, 0].set_ylabel("Previous Test Score")

# Graph 5: Pass and Fail Percentage

axes[1, 1].pie(
    [pass_students, fail_students],
    labels=["Passed", "Failed"],
    autopct="%1.1f%%",
    startangle=90
)

axes[1, 1].set_title("Pass and Fail Percentage")

# Hide the unused sixth graph area

axes[1, 2].axis("off")

plt.tight_layout()
plt.show()

# =====================================================
# 12. FINAL CONCLUSION
# =====================================================

print("\n12. FINAL CONCLUSION")
print("-" * 40)

print("Total Students:", total_students)
print("Passed Students:", pass_students)
print("Failed Students:", fail_students)

print(
    "Passing Probability:",
    round(p_pass * 100, 2), "%"
)

print(
    "Failing Probability:",
    round(p_fail * 100, 2), "%"
)

print("\nProject Completed Successfully!")

print("=" * 55)
print("                 THANK YOU")
print("=" * 55)