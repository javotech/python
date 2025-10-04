# 1. Create a tuple for a patient containing: (Name, Age, Blood Pressure, Heart Rate)
patient_vitals = ("John Smith", 45, "120/80", 72)

print("1. Patient Vitals Tuple:")
print(f"   Patient Record: {patient_vitals}")
print(f"   Type: {type(patient_vitals)}")
print(f"   Length: {len(patient_vitals)}\n")

# 2. Access and print the patient's age and heart rate
patient_name = patient_vitals[0]
patient_age = patient_vitals[1]
blood_pressure = patient_vitals[2]
heart_rate = patient_vitals[3]

print("2. Accessing Patient Information:")
print(f"   Patient Name: {patient_name}")
print(f"   Age: {patient_age} years")
print(f"   Blood Pressure: {blood_pressure}")
print(f"   Heart Rate: {heart_rate} bpm")

# Alternative way using tuple unpacking
name, age, bp, hr = patient_vitals
print(f"\n   Using Tuple Unpacking:")
print(f"   Age: {age} years, Heart Rate: {hr} bpm\n")

# 3. Explain why tuples are suitable for storing patient vitals
print("3. Why Tuples are Suitable for Patient Vitals:")
print("   - IMMUTABILITY: Patient records shouldn't be accidentally modified")
print("   - DATA INTEGRITY: Ensures vitals remain consistent and unaltered")
print("   - SECURITY: Prevents unauthorized changes to medical data")
print("   - HASHABILITY: Can be used as dictionary keys if needed")
print("   - PERFORMANCE: Faster than lists for fixed data")
print("   - READ-ONLY NATURE: Ideal for sensitive healthcare information\n")

# 4. Convert the tuple to a list, update the heart rate, and convert back to tuple
print("4. Updating Heart Rate (via List Conversion):")
print(f"   Original heart rate: {heart_rate} bpm")

# Convert to list
patient_list = list(patient_vitals)
print(f"   Converted to list: {patient_list}")

# Update heart rate (new reading)
patient_list[3] = 68  # New heart rate reading
print(f"   Updated list with new heart rate: {patient_list}")

# Convert back to tuple
updated_patient_vitals = tuple(patient_list)
print(f"   Converted back to tuple: {updated_patient_vitals}")
print(f"   New heart rate: {updated_patient_vitals[3]} bpm\n")

# 5. Create a tuple of 5 patients and extract all names
patients_tuple = (
    ("John Smith", 45, "120/80", 72),
    ("Maria Garcia", 32, "110/70", 68),
    ("David Chen", 58, "130/85", 75),
    ("Sarah Johnson", 29, "115/75", 70),
    ("Robert Brown", 67, "140/90", 80)
)

print("5. Tuple of 5 Patients:")
print("   Complete patient records:")
for i, patient in enumerate(patients_tuple, 1):
    print(f"   Patient {i}: {patient}")

# Extract all names using list comprehension
patient_names = [patient[0] for patient in patients_tuple]
print(f"\n   Extracted Patient Names: {patient_names}")

# Alternative method using map
patient_names_alt = list(map(lambda x: x[0], patients_tuple))
print(f"   Using map function: {patient_names_alt}")

# Display names in a formatted way
print(f"\n   Patient Names List:")
for i, name in enumerate(patient_names, 1):
    print(f"   {i}. {name}")