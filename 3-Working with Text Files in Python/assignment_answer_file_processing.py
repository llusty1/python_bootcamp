# with open('devices.txt') as f:
#     devices = f.read().splitlines()
#     # print(devices)
#
# mylist = list()
# for item in devices:
#     tmp = item.split(":")
#     mylist.append(tmp)
#
# # print(mylist)
#
# with open('devices.txt') as f:
#     devices =f.read()
#     # print(devices)


import csv
with open('devices.txt') as f:
    reader = csv.reader(f, delimiter=":")
    for row in reader:
        print(row)