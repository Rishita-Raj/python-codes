def main():
    try:
        a = int(input("Hey, Enter a number: "))
        print(a)
        return

        
    except Exception as e:
        print(e) 
        return


    finally: #iska kfunction ke undar aata hai finally hmesha chlta hai 
        print("Hey I am inside of finally")


main()