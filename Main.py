import csv
import random
import os

class stations:
    def __init__(self):
        pass

    def station_list(self,name,id):
        with open("station_list.csv" , "a") as file:
            writer = csv.writer(file)
            writer.writerow([name,id])
    def station_print():
        with open("station_list.csv","r") as file:
            reader = csv.reader(file)
            for station in reader:
                print(f"{station[0]} : {station[1]}")
    def station_id(self,source,destination):
        with open("station_list.csv","r") as file:
            reader = csv.reader(file)
        for station in reader:
            if station[1] == source:
                return station[0]
    def station_check(self,source):
        controll = 1
        with open("station_list.csv" , "r") as file:
            reader = csv.reader(file)
            for read in reader:
                if source == int(read[0]):
                    controll = 0
        return controll
    def station_name(self,id):
        with open("station_list.csv" , "r") as file:
            reader = csv.reader(file)
            reader = list(reader)
            for row in reader:
                if int(row[0]) == id:
                    return row[1]


class id:
    def id_check(id):
        with open("ticket_history.csv" , "r") as file:
            reader = csv.reader(file)
            reader = list(reader)
            for row in reader:
                if id == int(row[0]):
                    return 1
        return 0

class tickets:
    def __init__(self):
        pass
    def purchase(self,source,destination,price):
        self.source = source
        self.destination = destination
        self.price = price
        while 1 : 
            self.id = random.randint(1000,10001)
            if id.id_check(self.id):
                continue
            else:
                break
                

    def purchase_history(self,id,source,destination,price):
        with open("ticket_history.csv","a") as file:
            writer = csv.writer(file)
            writer.writerow([id,source,destination,price])
    def confirmation(self,id,station1,station2):                 
        print("\n  ____   Please Confirm Your Ticket Details   ___ \n")

        with open("ticket_history.csv" , "r") as file:
            reader = csv.reader(file)
            reader = list(reader)
            id = str(id)
            for ticket in reader:
                 if ticket[0] == id:
                    print(f"Ticket ID :- {ticket[0]}")
                    print(f"From :- {station1} ({ticket[1]})")
                    print(f"To :- {station2} ({ticket[2]}) ")
                    print(f"Total Price :- Rs. {ticket[3]}")                                                        # print(f"{ticket[0]} : {ticket[1]} : {ticket[2]}")
    def ticket_purchased(self,id):
        print(f"Ticket has been Purchased Successfully with TICKET NO. {id} .")
    def print_history(self):
        with open("ticket_history.csv" , "r") as file:
            counter = 1
            reader = csv.reader(file)
            reader = list(reader)
            for row in reader:
                print()
                print(f"No. {counter}")
                print()
                print(f"ID No :- {row[0]}")
                print(f"From :- {row[1]}")
                print(f"To :- {row[2]}")
                print(f"Total Price :- {row[3]}")
                print()
                counter += 1
    def ticket_cancel(self,id):
        with open("ticket_history.csv" , "r") as file:
            reader = csv.reader(file)
            reader = list(reader)
            with open ("ticket_history_u.csv" , "w") as newfile:
                writer = csv.writer(newfile)

                for row in reader:
                    if(int(row[0]) == id):
                        continue
                    else:
                        writer.writerow(row)
        os.replace("ticket_history_u.csv" , "ticket_history.csv")

    def ticket_check(self,id):
        controll = 1
        with open("ticket_history.csv" , "r") as file:
            reader = csv.reader(file)
            for read in reader:
                if id == int(read[0]):
                    controll = 0
        return controll



class user:
    def interface():
        print("1 : List the Available Stations ")
        print("2 : Purchase a Ticket ")
        print("3 : See Purchase History ")
        print("4 : Cancel a Ticket")
        print("5 : exit")

class price:
    def __init__(self):
        pass

    def price_final(self,source,destination):
        final_price = 10*abs(source - destination)
        return final_price
        




def main():
    
    try:
        
        station = stations()
        ticket = tickets()
        prices = price()
        print("\n-------| WELCOME TO KAPPA METRO SERVICES |-------\n")
        
        while(1):
            user.interface()
            print()
            reply = int(input("What would you like to do? (Number) : "))

            if reply == 1:
                print()
                print("------------ AVAILABLE STATIONS ------------")
                stations.station_print()
                print()
                print("-------------------------------------------")
                print()
            elif reply == 2:
                print()
                print("-------------------------------------------")
                print()
                                                                                       
                source = int(input("Enter Your Source Station (Number) : "))
                if (station.station_check(source) == 1):
                    print()
                    print("Invalid Source Station , Please Chose from the List! ")
                    continue
                destination = int(input("Enter Your Destination (Number) : "))
                if (station.station_check(destination) == 1):
                    print()
                    print("Invalid Destination , Please Chose from the List! ")
                    continue
                ticket.purchase(source,destination,prices.price_final(source,destination))
                ticket.purchase_history(ticket.id,source,destination,ticket.price)

                ticket.confirmation(ticket.id,station.station_name(source),station.station_name(destination))
                print()
                while 1:
                    reply2 = input("Enter Y to confirm or N to cancel : ")
                    if reply2.upper() == 'Y':
                        print()
                        print("-------------------------------------------")
                        print()
                        ticket.ticket_purchased(ticket.id)
                        print()
                        print("-------------------------------------------")
                        break
                    elif reply2.upper() == 'N':
                        print("Ticket Purchase Cancelled Successfully! \n")
                        ticket.ticket_cancel(ticket.id)
                        break
                    else:
                        print("Invalid Input! Please Try Again ")
                
            elif reply == 3:
                print()
                print()
                print("_________Ticket Purchase History_________ ")
                ticket.print_history()
                print("-------------------------------------------")

            elif reply == 4:
                print()
                try:
                    while 1:
                        print()
                        print("------------- TICKET CANCELLATION -------------")
                        print()
                        cancel_id = int(input("Enter The ID of The Ticket to cancel : "))
                        print()
                        if(ticket.ticket_check(cancel_id) == 1):
                            print(f"ID {cancel_id} not found! Please Try Again. ")
                            continue
                        else:
                            break
                    ticket.ticket_cancel(cancel_id)
                    print()
                    print(f"Ticket with ID :- {cancel_id} has been cancelled succesfully! ")
                    print()
                    print("-------------------------------------------")
                except (TypeError,ValueError):
                    print()
                    print("Invalid Input! Please Try Again. ")
                    print()
                    continue
            elif reply == 5:
                print()
                print("Thank You For Using KAPPA METRO SERVICES! ")
                exit()




            


    except (ValueError,TypeError):
        print("Please enter a valid Input !")






if __name__ == '__main__':
    main()


