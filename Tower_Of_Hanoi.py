def tower_of_hanoi(disk: int, from_rod: str, to_rod: str, aux_rod: str):
    if disk == 1:
        print("Move disk 1 from", from_rod, "to", to_rod)
        return
    tower_of_hanoi(disk-1, from_rod, aux_rod, to_rod)
    print("Move disk", disk, "from", from_rod, "to", to_rod)
    tower_of_hanoi(disk-1, aux_rod, to_rod, from_rod)

def main():
    n = int(input("Enter number of disk(s):- "))
    tower_of_hanoi(n, 'A', 'C', 'B')

if __name__ == "__main__":
    main()