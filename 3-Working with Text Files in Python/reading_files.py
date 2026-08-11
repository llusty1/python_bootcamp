f = open('configuration.txt')
content = f.read(5)
print(content)

content = f.read(3)
print(content)

print(f.tell()) # Shows current position of cursor within the file
f.seek(2)
content = f.read(3)
print(content)

f.seek(0)
content = f.read(3)
print(content)
print('#' * 50)
f = open('configuration.txt')
print(f.read())