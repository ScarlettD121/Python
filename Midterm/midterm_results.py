#Scarlett Dowdle
#November 6, 2026
#DESCRIPTION: start the Mathenator2000 and give results of each run at the end
import menu
import loop

results = []

def main():
    menu.welcome()
    loop.loop()
    for result in loop.results:
        if result is not None:
            results.append(result)
    print()
    print("-"*25)
    results_record()
    print()
    print("Thank you for using the Mathenator2000")

def results_record():
    print("A record of your results:")
    print(results)
    #print(type(results[0]))
    

main()