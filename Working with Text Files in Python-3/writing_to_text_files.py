# WRITING TO TEXT FILES

with open('myfile.txt', 'w') as f: #write will write and if the file doesn't exist it will create it.
    f.write("Just a line.\nJust a 2nd line.\n")
    #f.write("Just a 2nd line.")

with open('myfile.txt', 'a') as f: #append will add to the end of the text file
    f.write("Some text here.\n")
    f.write("Another text.")

with open('myfile.txt', 'r+') as f: # r+ adds content to the beginning of the file
    f.write("Line added with r+\n")