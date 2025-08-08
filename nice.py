import csv

# Sample text to be converted into CSV
text = """

Electronics,default.jpg,true
Clothing,fashion.jpg,true
Home Appliances,home_appliances.jpg,true
Books,books_image.jpg,false
Toys,toys_image.jpg,true
CHILD,toys_image.jpg,true
STUDENT,toys_image.jpg,true
TEACHER,toys_image.jpg,true

"""

# Split the text into lines
lines = text.strip().split("\n")

# Open a CSV file to write the data
with open('categories.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    
    # Write each line from the text into the CSV
    for line in lines:
        # Split the line by comma and write as a row in the CSV
        writer.writerow(line.split(","))

print("CSV file 'categories.csv' created successfully.")
