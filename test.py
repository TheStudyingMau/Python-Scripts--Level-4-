# Student Records (Test File)

import os

name = ""
id = ""
course = ""
studentlist = []

def clearconsolelines():
    os.system('cls')

def student(name, id, course="BSc CC"):
    person = {'Name:':name, 'ID:':id, 'Course:':course}
    studentlist.append(person)
    return person

def changerecord(confirmation):
    global name
    global id
    global course

    name = ""
    id = ""
    course = ""


    while confirmation.lower() == "yes":
        clearconsolelines()

        while name == "" or name.isdigit() == True:
            name = input("Enter student name: ")
            clearconsolelines()
            continue
        
        while id == "" or id.isdigit() != True:
            id = input("Enter ID: ")
            clearconsolelines()
            continue

        while course == "" or course.isdigit() == True:
            course = input("Enter course: ")
            clearconsolelines()
            continue

        student(name,id,course)
        return
        


while True:
    log = input("Would you like to add a student in the list?\n-yes -no \n")

    if log.lower() == "no":
        clearconsolelines()
        print("Logging off...")
        break   
    
    if log.lower() == "clear":
        clearconsolelines()
        continue

    if log == "" or log.isdigit() == True or log.lower() != "yes":
        clearconsolelines()
        continue
    
    changerecord(log)
    print(studentlist)
    
    
    
    




    