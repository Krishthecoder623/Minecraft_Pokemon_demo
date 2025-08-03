import random

# List of AP courses ordered from generally perceived easiest to hardest
# This ordering is based on publicly available data regarding average exam scores and difficulty ratings.
# Note that individual difficulty can vary greatly depending on student background, teacher, and school.
AP_courses = [
    "AP Environmental Science",
    "AP Human Geography",
    "AP Psychology",
    "AP Comparative Government and Politics",
    "AP European History",
    "AP United States Government and Politics",
    "AP English Literature and Composition",
    "AP United States History",
    "AP English Language and Composition",
    "AP Statistics",
    "AP Macroeconomics",
    "AP Microeconomics",
    "AP Spanish Language and Culture",
    "AP French Language and Culture",
    "AP Computer Science Principles",
    "AP Physics 1: Algebra-Based",
    "AP Biology",
    "AP Chemistry",
    "AP Calculus AB",
    "AP World History: Modern",
    "AP Physics 2: Algebra-Based",
    "AP Computer Science A",
    "AP Calculus BC",
    "AP Physics C: Mechanics",
    "AP Physics C: Electricity and Magnetism",
    "AP Chemistry",
    "AP Biology" # Note: Biology and Chemistry can vary in perceived difficulty
]

# Remove duplicates (if any) while maintaining order
AP_courses = list(dict.fromkeys(AP_courses))

# Randomly select one AP course from the list
random_course = random.choice(AP_courses)

# Print the randomly selected course
print(random_course)