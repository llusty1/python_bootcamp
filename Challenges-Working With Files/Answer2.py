with open('sample_file2.txt', 'r') as f:
    # reading the file in a list
    content = f.read().splitlines()
    # concatenating the list back into a string
    my_str = '\n'.join(content)
    print(my_str)