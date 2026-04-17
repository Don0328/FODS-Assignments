# Function to search for a country in a list
def find_country(countries, search):
    countries_lower = [c.lower() for c in countries]
    if search.lower() in countries_lower:
        return countries_lower.index(search.lower())
    else:
        return "Not Found in List"
# List of countries
country_list = ["Nepal", "India", "China", "USA", "UK", "Australia"]

# Taking input from user
search_term = input("Enter country to search: ")

# Function call
result = find_country(country_list, search_term)

# Display result
print("Result:", result)