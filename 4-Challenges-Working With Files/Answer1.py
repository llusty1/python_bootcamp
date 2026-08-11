with open('sample_file1.txt') as f:
    content = f.read().split()
    # print(content)

    # eliminating duplicates
    content = list(set(content))
    print(content)

# writing to file
with open('mac_unique.txt', 'w', newline='') as f:
    for mac in content:
        f.write(f'{mac}\n')