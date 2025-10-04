import numpy as np # type: ignore

# 1. Create a 2D array representing transaction volumes for 4 branches over 6 months
# Each row represents a branch, each column represents a month
transaction_volumes = np.array([
    [120, 150, 180, 200, 190, 210],  # Branch 1
    [80, 90, 110, 130, 140, 160],    # Branch 2
    [200, 220, 240, 260, 280, 300],  # Branch 3
    [60, 70, 85, 95, 110, 125]       # Branch 4
])

print("1. Transaction Volumes (4 branches × 6 months):")
print(transaction_volumes)
print(f"Array shape: {transaction_volumes.shape}\n")

# 2. Calculate total transactions per branch
total_per_branch = np.sum(transaction_volumes, axis=1)
print("2. Total transactions per branch:")
for i, total in enumerate(total_per_branch):
    print(f"Branch {i+1}: {total:,} transactions")

# 3. Identify branch with highest total transactions
max_branch_index = np.argmax(total_per_branch)
max_transactions = total_per_branch[max_branch_index]
print(f"\n3. Branch with highest total transactions:")
print(f"Branch {max_branch_index + 1} with {max_transactions:,} transactions")

# 4. Compute average monthly transaction volume across all branches
average_monthly = np.mean(transaction_volumes)
print(f"\n4. Average monthly transaction volume across all branches:")
print(f"{average_monthly:,.2f} transactions per month")

# 5. Reshape the array to 3x8 format and explain implications
reshaped_array = transaction_volumes.reshape(3, 8)
print("\n5. Reshaped array (3×8):")
print(reshaped_array)
print(f"New shape: {reshaped_array.shape}")

print("\nImplications of reshaping to 3×8:")
print("- Original structure (branch-month relationship) is lost")
print("- Data is now organized in 3 rows and 8 columns instead of 4×6")
print("- Total elements remain the same (24), but interpretation changes")
print("- Not recommended for this banking context as it breaks the logical grouping of branches and months")
print("- Useful primarily for mathematical operations where structure doesn't matter")