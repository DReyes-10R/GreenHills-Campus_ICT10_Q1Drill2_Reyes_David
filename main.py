from pyscript import display, document

def generate_message(e):
    name = document.getElementById('name').value
    age = document.getElementById('age').value
    school = document.getElementById('school').value

    # Clear previous message
    display("", target="output")

    # Assign to variables
    student_name = name
    student_age = age
    student_school = school

    # Multiline message with escape characters
    message = f"""\
Student Profile:
\tName  : \"{student_name}\"
\tAge   : {student_age}
\tSchool: {student_school}

{student_name} is currently {student_age} years old and studies at {student_school}.
NOTE: This message is built using a multiline string and escape characters.
"""

    display(message, target="output")
