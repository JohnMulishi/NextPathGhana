import csv

readings = []

with open('/home/jmulishi/Desktop/Next_Path_Ghana/session 5/Students_Package_Final/2_CTF_Lab/Lab_SoftwareEng_S05_EliRulebook/readings.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        readings.append(int(row['reading']))
        
Total = 0;
High = 0;
Low = 0;

for reading in readings:
    if reading >=50:
        Total = Total+reading
        High +=1
    else:
        Low+= 1
print("Total:", Total)
print("High count:", High)
print("Low count:,", Low)

#4e3694fec78b12ea