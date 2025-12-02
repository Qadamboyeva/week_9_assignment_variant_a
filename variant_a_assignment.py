
def format_roster(names):
    formatted_names = []
    
    #Iterate through the list of names.
    for name in names:
        stripped_name = name.strip()
        if stripped_name != "":
            uppercase_names = stripped_name.upper()
            formatted_names.append(uppercase_names)
    
    return formatted_names

student_list = [
    "  john doe ",
    "JANE SMITH",
    "   ",
    "alice wonderland",
    "bOb rOsS  "]


cleaned_roster = format_roster(student_list)
print(cleaned_roster)

#output ['JOHN DOE', 'JANE SMITH', 'ALICE WONDERLAND', 'BOB ROSS']







