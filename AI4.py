
"""
Title: Tower of Hanoi Using State Space Search
Aim: To generate the valid sequence of moves required
     to transfer all disks from source rod to destination rod.
"""

def tower_of_hanoi(n, source, auxiliary, destination):

    # Base Condition
    if n == 1:
        print(f"Move Disk 1: {source} -> {destination}")
        return

    # Move n-1 disks from source to auxiliary
    tower_of_hanoi(n - 1, source, destination, auxiliary)

    # Move the largest disk to destination
    print(f"Move Disk {n}: {source} -> {destination}")

    # Move n-1 disks from auxiliary to destination
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# Main Program
print("=" * 40)
print("       TOWER OF HANOI")
print("=" * 40)

n = int(input("Enter the number of disks: "))

if n <= 0:
    print("Please enter a positive number of disks.")

else:
    print("\nSequence of Moves:\n")

    tower_of_hanoi(n, 'A', 'B', 'C')

    print("\nTotal Minimum Moves:", 2**n - 1)

    print("\nProgram Executed Successfully!")
