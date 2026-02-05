'''Question 4 – Post office delivery (f-string)
For a post office delivery input the following details

last name
first name
country
city address
zipcode
Now print the following using print(f"...")

FOR: {last-name}, {first-name}
COUNTRY: {country}
ADDRESS: {city address}
ZIPCODE: {zipcode}'''

last_name = str(input("Enter the last name: "))
while True:
    if last_name.isalpha() == False:
        last_name = str(input("Enter the last name: "))
    else:
        break

first_name = input("Enter the first name: ")
while True:
    if first_name.isalpha() == False:
        first_name = input("Enter the first name: ")
    else:
        break

country = str(input("Enter the country: "))
while True:
    if country.isalpha() == False:
        country = input("Enter the first name: ")
    else:
        break

city_address = str(input("Enter the city address: "))
while True:
    if city_address.isalpha() == False:
        city_address = str(input("Enter the city address: "))
    else:
        break

while True:
    zipcode = input("Enter the zipcode: ")
    if zipcode.isdigit():
        zipcode = int(zipcode)
        break
    else:
        print("put only number")

print(f"{last_name}, {first_name} \ncountry: {country} \ncity adress: {city_address} \nzipcode: {zipcode}".title())