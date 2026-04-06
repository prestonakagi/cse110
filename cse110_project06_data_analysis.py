# Data analysis of life expectancies
# For creativity, input country and find the minimum, maximum, and average life expectancies of that country.

life_expectancy_lines = []

with open("life-expectancy.csv") as life_expectancy_csv:
    for line in life_expectancy_csv:
        clean_line = line.strip()
        line_parts = clean_line.split(",")
        life_expectancy_lines.append(line_parts)

#print(life_expectancy_lines)
#print()
#print(life_expectancy_lines[0]) 
# index 0 is column headers: "Entity" [area name], "Code" [3 capital letters, some blank "", 4 capital letters_3 capital letters], "Year", "Life expectancy (years) [years in floats but strings]"
#print(life_expectancy_lines[1]) # index 1 is first data entry

# make lists of each column and append respective data
areas_entities = []
codes = []
years = []
life_expectancies = []
for entry in life_expectancy_lines:
    areas_entities.append(entry[0])
    codes.append(entry[1])
    years.append(entry[2])
    life_expectancies.append(entry[3])
    # each lists' index 0 is header, index 1 is first entry!

# convert years' string entries into integers
for index in range(1, len(years)):
    years[index] = int(years[index])

# convert life expectancies' string entries into floats
for index2 in range(1, len(life_expectancies)):
    life_expectancies[index2] = float(life_expectancies[index2])

#print(codes)

max_exp_area = ""
max_exp_year = 0
min_exp_area = ""
min_exp_year = 0

print()
year = int(input("Enter the year of interest: "))

smallest_pos = 10000000000000000000000000000
# make a minimum function
def find_minimum_expectancy(search_list=[]):
    # Find minimum life expectancy of entire csv and get the area and year.
    global smallest_pos
    global min_exp_area
    global min_exp_year
    for i in range(1, len(search_list)):
        if search_list[i] > 0 and search_list[i] <= smallest_pos:
            smallest_pos = search_list[i]
            #return smallest_pos # equals 27.638 and equals max function's return. Don't know why.
            min_exp_area = areas_entities[i]
            min_exp_year = years[i]
        elif search_list[i] <= 0:
            print("That is not a valid input.")

largest = -10000000000000000000000000000
# make a maximum function
def find_maximum_expectancy(search_list=[]):
    # Find maximum life expectancy of entire csv and get the area and year.
    global largest
    global max_exp_area
    global max_exp_year
    for j in range(1, len(search_list)):
        if search_list[j] >= largest:
            largest = search_list[j]
            #return largest # equals 27.638 and equals min function's return. Don't know why.
            max_exp_area = areas_entities[j]
            max_exp_year = years[j]

max_expectancy = find_maximum_expectancy(search_list= life_expectancies)
min_expectancy = find_minimum_expectancy(search_list= life_expectancies)


print(f"\nThe overall max life expectancy is: {largest} from {max_exp_area} in {max_exp_year}")
#print(f"\nThe overall max life expectancy is: {max_expectancy}")
#print(f"The overall min life expectancy is: {min_expectancy}")
print(f"The overall min life expectancy is: {smallest_pos} from {min_exp_area} in {min_exp_year}")

# find average life expectancy for certain year (variable year). 
# Then for that year, find area with the min life expectancy and area with the max life expectancy.

yr_min_expect_area = ""
yr_min_expect = 0
yr_max_expect_area = ""
yr_max_expect = 0
smallest_pos2 = 10000000000000000000000000000
largest2 = -10000000000000000000000000000

life_expectancies_of_year = []
areas_le_of_year = []
total_life_expectancies_of_year = 0
for k in range(1, len(life_expectancies)):
    if years[k] == year:
        life_expectancies_of_year.append(life_expectancies[k])
        areas_le_of_year.append(areas_entities[k])

for m in life_expectancies_of_year:        
    total_life_expectancies_of_year += m
        
yr_avg_expect = total_life_expectancies_of_year / len(life_expectancies_of_year)

print(f"\nFor the year {year}:")
#print(f"\nThe year's sum of life expectancies was {total_life_expectancies_of_year} and length of list was {len(life_expectancies_of_year)}")
print(f"The average life expectancy across all areas was {yr_avg_expect:.2f}")

def find_maximum_expectancy_of_year(search_list=[]):
    # Find maximum life expectancy of certain year and get the area.
    global largest2
    global yr_max_expect_area
    global yr_max_expect
    for n in range(1, len(search_list)):
        if search_list[n] >= largest2:
            largest2 = search_list[n]
            yr_max_expect_area = areas_le_of_year[n]

def find_minimum_expectancy_of_year(search_list=[]):
    # Find minimum life expectancy of certain year and get the area.
    global smallest_pos2
    global yr_min_expect_area
    global yr_min_expect
    for q in range(1, len(search_list)):
        if search_list[q] > 0 and search_list[q] <= smallest_pos2:
            smallest_pos2 = search_list[q]
            yr_min_expect_area = areas_le_of_year[q]
        elif search_list[q] <= 0:
            print("That is not a valid input.")


find_maximum_expectancy_of_year(search_list= life_expectancies_of_year)
find_minimum_expectancy_of_year(search_list= life_expectancies_of_year)
print(f"The max life expectancy was in {yr_max_expect_area} with {largest2}")
print(f"The min life expectancy was in {yr_min_expect_area} with {smallest_pos2}")

# input area/country, then show min, max, avg life expectancy for that country
areas_set = set(areas_entities)
areas_list = list(areas_set)
#print(areas_list)

print()
where = input("What country's life expectancy are you interested in? ")

keep_looking = ""

while keep_looking.lower() != "quit":
    if where.capitalize() not in areas_list:
        print("No data for that country, or that is not a country or area.")
        where = input("What country's life expectancy are you interested in (Type quit to quit)? ")
        if where.lower() == "quit":
            keep_looking = "quit"
    else:
        keep_looking = "quit"

#print("loop done") # the loop is good

life_expectancies_from_country = []
smallest_pos3 = 10000000000000000000000000000
largest3 = -10000000000000000000000000000
total_life_expectancy_from_country = 0
avg_life_expectancy_from_country = 0

def find_life_expectancies_from_country():
    # Find minimum, maximum, and average life expectancies of certain country/area.
    global where
    global life_expectancies_from_country
    global smallest_pos3
    global largest3
    global total_life_expectancy_from_country
    global avg_life_expectancy_from_country

    for r in range(1, len(areas_entities)):
        if areas_entities[r] == where.capitalize():
            life_expectancies_from_country.append(life_expectancies[r])

    for s in range(1, len(life_expectancies_from_country)):
        if life_expectancies_from_country[s] >= largest3:
            largest3 = life_expectancies_from_country[s]
    for t in range(1, len(life_expectancies_from_country)):
        if life_expectancies_from_country[t] > 0 and life_expectancies_from_country[t] <= smallest_pos3:
            smallest_pos3 = life_expectancies_from_country[t]
    
    for u in life_expectancies_from_country:        
        total_life_expectancy_from_country += u
        
    avg_life_expectancy_from_country = total_life_expectancy_from_country / len(life_expectancies_from_country)


find_life_expectancies_from_country()

#print(sorted(life_expectancies_from_country)) # check min and max life expectancies

print(f"In {where.capitalize()}, the minimum life expectancy was {smallest_pos3}")
print(f"In {where.capitalize()}, the maximum life expectancy was {largest3}")
print(f"In {where.capitalize()}, the average life expectancy was {avg_life_expectancy_from_country}")