population={'china':123,
            'india':333,
            'america':32,
            'russia':435
            }
def addition():
    country_name=(input("enter your country:")).lower()
    # country_name=country_name
    if country_name in population:
        print(f" this {country_name} is already listed...")
        return
    print(f"enter the population for the {country_name}")
    p=input()
    population[country_name]=p
    print(f" {country_name} added.....")
def remove():
    country_name = input("enter your country:")
    country_name = country_name.lower()
    if country_name in population:
        del population[country_name]
        print(f" {country_name} removed......")
    else:
        print( " its is not listed.....")
def query():
    country_name = input("enter your country:")
    country_name = country_name.lower()
    if country_name in population:
        print(f" the {country_name} has a {population[country_name]} crore of population")
        return
    print(" this country is not listed......")
def print_all():
    print(population.keys(),population.values(),sep="\n")
def main():
    while True:
        option = int(input("\n 1.Add\n 2.Remove\n 3.Query\n 4.Terminate \n 5.Print all\n" + "\n Enter Your Option:"))
        if option==1:
            addition()
        elif option==2:
            remove()
        elif option==3:
            query()
        elif option==4:
            print(" Terminated...")
            break
        elif option==5:
            print_all()
        else:
            print(" you entered  wrong option ")

if __name__=='__main__':
    main()




 