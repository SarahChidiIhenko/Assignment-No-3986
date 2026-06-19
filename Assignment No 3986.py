#Exercise 3 — Your Street as a Data Structure
#Topics:  Lists · Tuples · Sets · Loops
#Create a list of tuples for 8 buildings on a street you know: (building_name, type, year_built). 
# Find the oldest building, all unique building types as a set, buildings built after 2000, and average age. 
# Print a full report.



from datetime import datetime

# List of tuples for 8 buildings on Ukasanya Street
street = [
    ("St. Peter's Church", "Cathedral", 1997),
    ("City Supermarket", "Bungalow", 2001),
    ("Mr. John's Family House", "Duplex", 2000),
    ("Royal Hotel", "Hotel", 2015),
    ("Community Health Centre", "Hospital", 1995),
    ("Bright Future School", "School", 2008),
    ("First Bank Branch", "Bank", 2012),
    ("Mama Nkechi Restaurant", "Restaurant", 2005)
]

current_year = datetime.now().year

# Find oldest building
oldest = street[0]

for building in street:
    if building[2] < oldest[2]:
        oldest = building

# Get unique building types
building_types = set()

for building in street:
    building_types.add(building[1])

# Buildings built after 2000
built_after_2000 = []

for building in street:
    if building[2] > 2000:
        built_after_2000.append(building)

# Calculate average age
total_age = 0

for building in street:
    age = current_year - building[2]
    total_age += age

average_age = total_age / len(street)

# Print report
print("===== STREET REPORT =====\n")

print("Buildings on the street:")
for building in street:
    print(f"{building[0]} - {building[1]} - Built in {building[2]}")

print("\nOldest Building:")
print(oldest)

print("\nUnique Building Types:")
print(building_types)

print("\nBuildings Built After 2000:")
for building in built_after_2000:
    print(building)

print(f"\nAverage Building Age: {average_age:.2f} years")



#Exercise 9 — Movie Night Negotiator
#Topics: Sets · Lists · Conditions
#You and two friends each have a list of 8 movies you actually want to watch. 
# Convert each to a set. Find: movies all three agree on, movies only you want, movies only two people want (and which two), 
# and the best "compromise pick" ranked by most agreed-upon.


# Movie lists

my_movies = [
    "Blended",
    "Mr Bones",
    "Terminator",
    "Michael",
    "The Greatest Showman",
    "Avatar",
    "Titanic",
    "Moana"
]

friend1_movies = [
    "Blended",
    "Avatar",
    "Titanic",
    "Black Panther",
    "The Greatest Showman",
    "Frozen",
    "Jumanji",
    "Terminator"
]

friend2_movies = [
    "Blended",
    "Mr Bones",
    "Avatar",
    "Spider-Man",
    "The Greatest Showman",
    "Moana",
    "Encanto",
    "Black Panther"
]

# Convert lists to sets

my_set = set(my_movies)
friend1_set = set(friend1_movies)
friend2_set = set(friend2_movies)

# Movies all three agree on

all_three = my_set & friend1_set & friend2_set

# Movies only I want

only_me = my_set - friend1_set - friend2_set

# Movies wanted by exactly two people

me_friend1 = (my_set & friend1_set) - friend2_set
me_friend2 = (my_set & friend2_set) - friend1_set
friend1_friend2 = (friend1_set & friend2_set) - my_set

# Find compromise picks (ranked by agreement)

all_movies = my_set | friend1_set | friend2_set

movie_scores = []

for movie in all_movies:
    score = 0

    if movie in my_set:
        score += 1

    if movie in friend1_set:
        score += 1

    if movie in friend2_set:
        score += 1

    movie_scores.append((movie, score))

movie_scores.sort(key=lambda x: x[1], reverse=True)

# Print report

print("===== MOVIE NIGHT REPORT =====\n")

print("Movies all three agree on:")
print(all_three)

print("\nMovies only I want:")
print(only_me)

print("\nMovies wanted by only me and Friend 1:")
print(me_friend1)

print("\nMovies wanted by only me and Friend 2:")
print(me_friend2)

print("\nMovies wanted by only Friend 1 and Friend 2:")
print(friend1_friend2)

print("\nBest compromise picks (highest agreement first):")

for movie, score in movie_scores:
    print(movie, "-", score, "vote(s)")



    #Exercise 8 — The Vowel DNA Test
#Topics: Strings · Sets · Loops
#Combine your full name + your mother's full name + the street you grew up on into one string. 
# Find: total characters (no spaces), unique letters as a set, vowel percentage, the most repeated letter, 
# and whether the string contains all 5 vowels.


# Combine the strings

text = "Sarah Chidi Ihenko Chinyere Chidi Ihenko 4 Ukasanya Street"

# Remove spaces for character count
no_spaces = text.replace(" ", "")

# Total characters (excluding spaces)
total_characters = len(no_spaces)

# Unique letters (ignore numbers and convert to lowercase)
letters_only = ""

for char in no_spaces.lower():
    if char.isalpha():
        letters_only += char

unique_letters = set(letters_only)

# Count vowels
vowels = "aeiou"
vowel_count = 0

for char in letters_only:
    if char in vowels:
        vowel_count += 1

vowel_percentage = (vowel_count / len(letters_only)) * 100

# Find the most repeated letter
letter_count = {}

for char in letters_only:
    if char in letter_count:
        letter_count[char] += 1
    else:
        letter_count[char] = 1

most_repeated = ""
highest_count = 0

for letter, count in letter_count.items():
    if count > highest_count:
        highest_count = count
        most_repeated = letter

# Check if all five vowels are present
contains_all_vowels = True

for vowel in vowels:
    if vowel not in unique_letters:
        contains_all_vowels = False

# Print report

print("===== VOWEL DNA TEST =====\n")

print("Combined String:")
print(text)

print("\nTotal characters (excluding spaces):")
print(total_characters)

print("\nUnique letters:")
print(unique_letters)

print("\nVowel percentage:")
print(f"{vowel_percentage:.2f}%")

print("\nMost repeated letter:")
print(f"{most_repeated} ({highest_count} times)")

print("\nContains all five vowels?")
print(contains_all_vowels)



#Exercise 6 — Class Attendance Tracker
#Topics:Sets · Loops · Conditions
#Create a set of all students in your class (at least 10 names). 
# Then create separate sets for students who attended Monday, Tuesday, and Wednesday. 
# Use set operations to find who attended all 3 days, 
# who missed at least one, who only came once, and who never attended at all.



# Set of all students in the class

all_students = {
    "Elijah Anointing",
    "Chukwuemeka Precious",
    "Nwabuko Micheal",
    "Chimezie Prosper",
    "Calebson Fallse",
    "Sarah Chidi",
    "Joseph Clinton",
    "Ihedioha Charles",
    "Blessing Grace",
    "David Samuel"
}

# Students who attended on Monday

monday = {
    "Elijah Anointing",
    "Chukwuemeka Precious",
    "Sarah Chidi",
    "Joseph Clinton",
    "Ihedioha Charles",
    "Blessing Grace"
}

# Students who attended on Tuesday

tuesday = {
    "Elijah Anointing",
    "Nwabuko Micheal",
    "Sarah Chidi",
    "Chimezie Prosper",
    "Joseph Clinton",
    "David Samuel"
}

# Students who attended on Wednesday

wednesday = {
    "Elijah Anointing",
    "Sarah Chidi",
    "Calebson Fallse",
    "Joseph Clinton",
    "Blessing Grace",
    "David Samuel"
}

# Students who attended all three days

all_three = monday & tuesday & wednesday

# Students who attended at least one day

attended = monday | tuesday | wednesday

# Students who missed at least one day

missed_at_least_one = all_students - all_three

# Students who attended only once

only_once = set()

for student in all_students:
    count = 0

    if student in monday:
        count += 1

    if student in tuesday:
        count += 1

    if student in wednesday:
        count += 1

    if count == 1:
        only_once.add(student)

# Students who never attended

never_attended = all_students - attended

# Print report

print("===== CLASS ATTENDANCE REPORT =====\n")

print("Students who attended all 3 days:")
print(all_three)

print("\nStudents who missed at least one day:")
print(missed_at_least_one)

print("\nStudents who attended only once:")
print(only_once)

print("\nStudents who never attended:")
print(never_attended)