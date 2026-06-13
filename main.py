from datetime import date
from tqdm import tqdm

totalcost=55
goal=date(2026, 9, 1)
daysuntil=(goal-date.today()).days
hrstoday=int(input("Enter the number of hours you have completed today: "))

with open("hrs.txt","r") as f:
    totalhrscompleted=int(f.read())
    totalhrscompleted=int(totalhrscompleted+hrstoday)
    hrsperday=(totalcost-totalhrscompleted)/daysuntil
    print(f"{hrsperday} Hrs per day to do!")
    print(f"Only {totalcost-totalhrscompleted} Hrs left to complete the goal!")
    bar = tqdm(total=totalcost, desc="Hours completed", bar_format="{desc}: {percentage:.0f}%|{bar}| {n}/{total} hrs", colour="green")
    bar.update(totalhrscompleted)
    bar.close()
    with open("hrs.txt", "w") as f:
        f.write(str(totalhrscompleted))

