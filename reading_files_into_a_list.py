# READING FILES INTO A LIST

# 1. f.read().splitlines()
with open('configuration.txt') as f:
    content = f.read().splitlines()
    print(content)
print('#' * 90)

# 2. f.readlines()
with open('configuration.txt') as f:
    content = f.readlines()
    print(content)
print('#' * 90)

with open('configuration.txt') as f:
    print(f.readline(), end='')
    print(f.readline())

print('#' * 90)
# 3. list(f)
with open('configuration.txt') as f:
    content = list(f)
    print(content)
print('#' * 90)
# iterate over a file
with open('configuration.txt') as f:
    for line in f:
        print(line, end="")