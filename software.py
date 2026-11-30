from datetime import datetime


def prompt(label):
    while True:
        value = input(f"{label}: ").strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def prompt_number(label, number_type=float):
    while True:
        try:
            value = number_type(prompt(label))
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            kind = "whole number" if number_type is int else "number"
            print(f"Please enter a valid {kind}.")


def print_section(title):
    print(f"\n{title}")
    print("-" * len(title))


print("=" * 44)
print("          PATIENT TEST REQUEST")
print("=" * 44)

patient_name = prompt("Patient name")
age = prompt_number("Age", int)
sex = prompt("Sex (Male/Female)").title()
weight = prompt_number("Body weight (kg)")
address = prompt("Address")
doctor_name = prompt("Doctor's name")
signature = prompt("Signature")
complaint = prompt("Patient complaint")
diagnosis = prompt("Suggested diagnosis")

print_section("PATIENT INFORMATION")
print(f"Patient Name : {patient_name}")
print(f"Age          : {age}")
print(f"Sex          : {sex}")
print(f"Weight       : {weight:g} kg")
print(f"Address      : {address}")
print(f"Date         : {datetime.now().strftime('%d %B %Y, %I:%M %p')}")

print_section("CLINICAL INFORMATION")
print(f"Complaint    : {complaint}")
print(f"Diagnosis    : {diagnosis}")

print_section("ROUTINE BLOOD EXAMINATION")
blood_tests = [
    "Blood smear",
    "Malaria Rapid Diagnostic Test (MRDT)",
    "Hemoglobin",
    "Blood group",
    "Blood glucose",
    "Random blood glucose (RBG)",
    "Fasting blood glucose (FBG)",
    "Erythrocyte sedimentation rate (ESR)",
]
for test in blood_tests:
    print(f"[ ] {test}")
print("[ ] Other: ______________________________")

print_section("ROUTINE URINE EXAMINATION")
urine_tests = [
    "Macroscopic examination",
    "Microscopic examination",
    "Urobilinogen",
    "Blood",
    "Protein",
    "Ketones",
    "Glucose",
    "Specific gravity",
    "pH",
    "Leukocytes",
    "Nitrite",
]
for test in urine_tests:
    print(f"[ ] {test}")

print_section("SEROLOGICAL TESTS")
serological_tests = ["Widal test", "VDRL", "Pregnancy test (UPT)", "RPR", "H. pylori"]
for test in serological_tests:
    print(f"[ ] {test}")

print_section("AUTHORIZATION")
print(f"Doctor's name : {doctor_name}")
print(f"Signature     : {signature}")
print("-" * 44)
