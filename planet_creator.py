print("=================================")
print("STELLAR FORGE")
print("=================================")
planet_name=input("Enter the planet name: ")
print()
gravity=float(input("Enter the gravity of the planet (in m/s^2): "))
print()
star_name=input("Enter the name of the star the planet orbits:").lower()
print()
solarsystem_name=input("Enter the name of the solar system:").lower()
print()
planet_type=input("Enter the type of planet(eg:terrestrial, gas giant, ice giant, dwarf planet,etc): ").lower()
print()
star_type=input("Enter the type of star the planet orbits (eg:red dwarf, blue giant, yellow dwarf,etc): ").lower()
print()
distance=float(input("Enter the distance of the planet from its star (in AU): "))
print()
moons=int(input("Enter the number of moons: "))
print()
print("=================================")
print("Compiling planetary profile............")
print("=================================")
print()
print("Planet name:", planet_name)
print()
print("Gravity:", gravity, "m/s^2")
print()
print("Star name:", star_name)
print()
print("Solar system name:", solarsystem_name)
print()
print("Planet type:", planet_type)
print()
print("Star type:", star_type)
print()
print("Distance from star:", distance, "AU")
print()
print("Number of moons:", moons)
print()
if moons==0:
    print("This planet has no natural satellites.")
elif moons==1:
    print("This planet has 1 natural satellite.")
else:
    print("This planet has", moons, "natural satellites.")
print()
if gravity<=5:
    print("this planet has low gravity")
elif gravity<=15:
    print("this planet has moderate gravity")
else:
    print("this planet has high gravity")
print()
if star_type=="red dwarf":
    if star_type=="red dwarf":
        print("WARNING:planet may experience strong stellar flares and radiation from the star")
    if distance<0.1:
        print("planet is too close to the star and the surface temperature is extremely high")
        print("liquid water is unlikely")
    elif 0.1<=distance<=0.4:
            print("planet is in the habitable zone of the star")
            print("Liquid surface water may exist if atmospheric conditions are suitable.")
            print("Habitability depends on additional planetary characteristics.")
    else:
        print("planet is too far from the star and surface temperature is extremely low")
        print("liquid water is unlikely")
if star_type=="brown dwarf":
    if star_type=="brown dwarf":
        print("WARNING: brown dwarfs emit very little heat and light")
        print("naturally habitable planets are uncommon")
        print("life may exist under unusual conditions")
    if distance<0.01:
        print("planet is too close to the star and the surface temperature is extremely high")
        print("liquid water is unlikely")
    elif 0.01<=distance<=0.04:
        print("planet is in the habitable zone of the star")
        print("Liquid surface water may exist if atmospheric conditions are suitable.")
        print("Habitability depends on additional planetary characteristics.")
    else:
        print("planet is too far from the star and surface temperature is extremely low")
        print("liquid water is unlikely")
if star_type=="yellow dwarf": 
    if distance<0.95:
        print("planet is too close to the star and the surface ")
        print("liquid water is unlikely")
    elif 0.95<=distance<=1.6:
        print("planet is in the habitable zone of the star")
        print("Liquid surface water may exist if atmospheric conditions are suitable.")
        print("Habitability depends on additional planetary characteristics.")
    else:
        print("planet is too far from the star and surface temperature is extremely low")
        print("liquid water is unlikely")
if star_type=="blue giant":
    if star_type=="blue giant":
        print("WARNING: blue giant stars have extremely short lifespans")
        print("Complex life is unlikely to evolve before the star reaches the end of its life cycle")
    if distance<100:
        print("planet is too close to the star and the surface temperature is extremely high")
        print("liquid water is unlikely")
    elif 100<=distance<=350:
        print("planet is in the habitable zone of the star")
        print("Liquid surface water may exist if atmospheric conditions are suitable.")
        print("Habitability depends on additional planetary characteristics.")
    else:
        print("planet is too far from the star and surface temperature is extremely low")
        print("liquid water is unlikely ")
if star_type=="blue-white": 
    if star_type=="blue-white":
        print("WARNING: blue-white stars have short lifespans and are very hot")
    elif distance>20:
        print("planet is too close to the star and the surface ")
        print("liquid water is unlikely")
    elif 20<=distance<=75:
        print("planet is in the habitable zone of the star")
        print("Liquid surface water may exist if atmospheric conditions are suitable.")
        print("Habitability depends on additional planetary characteristics.")
    else:
        print("planet is too far from the star and surface temperature is extremely low")
        print("liquid water is unlikely")
if star_type=="yellow-white": 
    if distance>1.5:
        print("planet is too close to the star and the surface ")
        print("liquid water is unlikely")
    elif 1.5<=distance<=3:       
        print("planet is in the habitable zone of the star")
        print("Liquid surface water may exist if atmospheric conditions are suitable.")
        print("Habitability depends on additional planetary characteristics.")
    else:
        print("planet is too far from the star and surface temperature is extremely low")
        print("liquid water is unlikely")
if star_type=="white":
    if star_type=="white":
        print("WARNING: yellow-white stars have short lifespans and are hot and bright") 
    if distance>5:
        print("planet is too close to the star and the surface ")
        print("liquid water is unlikely")
    elif 5<=distance<=20:
        print("planet is in the habitable zone of the star")
        print("Liquid surface water may exist if atmospheric conditions are suitable.")
        print("Habitability depends on additional planetary characteristics.")
    else:
        print("planet is too far from the star and surface temperature is extremely low")
        print("liquid water is unlikely")
if star_type=="orange dwarf":
    if distance<0.4:
        print("planet is too close to the star and the surface ")
        print("liquid water is unlikely")
    elif 0.4<=distance<=0.8:
        print("planet is in the habitable zone of the star")
        print("Liquid surface water may exist if atmospheric conditions are suitable.")
        print("Habitability depends on additional planetary characteristics.")
    else:
        print("planet is too far from the star and surface temperature is extremely low")
        print("liquid water is unlikely")
print()

