#Khaile Vallejo
#Module 7.2 Assignment

def city_country(city, country, population='', language=''):
    # Return formatted city, country, population, and language information.

    city_info = f"{city.title()}, {country.title()}"

    if population:
        city_info += f" - population {population}"

    if language:
        city_info += f", {language.title()}"

    return city_info


print(city_country("santiago", "chile"))
print(city_country("paris", "france", "68,000,000"))
print(city_country("tokyo", "japan", "123,000,000", "japanese"))