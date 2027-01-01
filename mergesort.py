
# Input two sorted lists
A = list(map(int, input("List A: ").split()))
B = list(map(int, input("List B: ").split()))

# Initialize pointers
i = 0
j = 0
merged = []

# Merge using two pointers
while i < len(A) and j < len(B):
    if A[i] <= B[j]:
        merged.append(A[i])
        i += 1
    else:
        merged.append(B[j])
        j += 1

# Add remaining elements
while i < len(A):
    merged.append(A[i])
    i += 1

while j < len(B):
    merged.append(B[j])
    j += 1

# Display merged list
print("Merged:", *merged)
