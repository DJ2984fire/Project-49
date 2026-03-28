with open("subjects.txt", "r+") as file:
    content = file.read()
    content = content.replace("Python", "Machine Learning")
    file.seek(0)
    file.write(content)