def average (numbers):
    avr = 0
    for i in range(len(numbers)):
        avr = avr + numbers[i]
    avr = avr/len(numbers)
    return avr

def maximum (numbers):
    highest_number = max(numbers)
    return highest_number

def minimum (numbers):
    lowest_number = min(numbers)
    return lowest_number

Health = {"Sleep Time" : [],"Screen Time" : [],"Steps" : [],"Water Intake" : []}
Log_Names = ["Sleep Time", "Screen Time",  "Steps", "Water Intake"]
Log_Measurements = ["Hours", "Hours", "Steps", "Glasses"]

for a in range(7):
    print(f"Day {a+1}")
    for b in range(4):
        Health[Log_Names[b]].append(int(input(f"Enter {Log_Names[b]} ({Log_Measurements[b]}): ")))
    print("\n")

print(Health)
print("=== MY 7-DAY PERSONAL HEALTH TRACKER SUMMARY ===")
for a in range(4):
    b = Health[Log_Names[a]]
    print(f"Average {Log_Names[a]}: {round(average(b), 2)}")
for a in range(2):
    print(f"Highest {Log_Names[a]}: {maximum(b)}")
    print(f"Lowest {Log_Names[a]}: {minimum(b)}")
print("\n")
for a in range(4):
    b =  b = Health[Log_Names[a]]
    print(f"Highest {Log_Names[a]}: Day {b.index(maximum(b))+ 1}({maximum(b)} {Log_Measurements[a]})")
    print(f"Lowest {Log_Names[a]}: Day {b.index(minimum(b))+ 1}({minimum(b)} {Log_Measurements[a]})")
    print("\n")

for a in range(4):
    print(f"Difference in {Log_Names[a]}: {maximum(b)-minimum(b)}")