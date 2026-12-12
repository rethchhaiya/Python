from shipment import *


def inputid(message) :
    id = input("Enter id you want to " + message + ": ")

    return id

while True :
    mainFeature()
    choice = int(input("Enter your choice : "))

    match choice :
        case 1 :
            shipment = new_data()
            # print(type(shipment)) type dict
            addNewShipment(shipment)
        case 2 :
            viewAllShipment()
        
        case 3 :
            id = inputid()
            searchShipment(id)
        
        case 4 :
            id = inputid("search")
            updateShipment(id)

        case 5 :
            delivery_cost()

        case 6 :
            id = inputid("delete")
            delete_shipment(id)
    if choice == 0 :

        break



