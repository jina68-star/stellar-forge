planet_radius=float(input("Enter the radius of the planet(earth radii, i.e Earth=1):"))
planet_mass=float(input("Enter the mass of the planet(earth masses, i.e Earth=1):"))
temperature=float(input("Enter the average surface temperature of the planet(in Celsius): "))
water_coverage=float(input("Enter the water coverage of the planet( in %): "))
atmosphere=input("Is the atmosphere present? (Y/N): ").lower()
if atmosphere=="y":
    dominant_gases=input("Enter the dominant gases in the atmosphere (eg: nitrogen, oxygen, hydrogen, methane, etc): ").lower()
    print()
else:
    print("Since this planet has no atmosphere, there is no weather or breathable on this planet. It is unlikely to support life as we know it")
planet_density=planet_mass/(planet_radius**3)*5.51
print("=================================")
print("Compiling plantary profile...............")
print("=================================")
print()
if planet_radius>8:
    if planet_mass<=400:
        planet_type="Gas giant"
        print("Planet type:", planet_type)
    elif planet_mass<50:
        planet_type = "Unusual Low-Mass Giant"
        print("Planet type:", planet_type)
        print("⚠ Scientific Note:")
        print("This planet is larger than expected for its mass.")
        print("It may be a super-puff planet with an extended atmosphere.")
    else:
        planet_type = "Massive gas giant"
        print("Planet type:", planet_type)
elif 3<=planet_radius<8:
    if planet_mass<=50:
        planet_type="Ice giant"
        print("Planet type:", planet_type)
    elif planet_mass<10:
        planet_type = "Unusual Low-Mass Planet"
        print("Planet type:", planet_type)
        print("⚠ Scientific Note:")
        print("This planet has a lower mass than expected for an ice giant.")
        print("A world like this would have an extremely low density and may belong to the rare class of 'super-puff' planets with extended hydrogen-helium atmospheres.")
    else:
        planet_type = "Massive ice giant"
        print("Planet type:", planet_type)
else:
    if water_coverage>=90:
        planet_type="Ocean world"
        print("Planet type:", planet_type)
    elif temperature<=-50:
        planet_type="Ice world"
        print("Planet type:", planet_type)
    elif 20<=temperature<=150 and water_coverage<=10:
        planet_type="Desert world"
        print("Planet type:", planet_type)
    else:
        planet_type="Terrestrial planet"
        print("Planet type:", planet_type)
print()
print("Planet radius:", planet_radius, "Earth radii")
print()
print("Planet mass:", planet_mass, "Earth masses")
print()
print("Planet density:", round(planet_density, 2), "g/cm^3")
print()
print("Average surface temperature:", temperature, "Celsius")
print()
print("Water coverage:", water_coverage, "%")
print()
if atmosphere=="y":
    print("Dominant gases in the atmosphere:", dominant_gases)
else:
    print("This planet has no atmosphere")