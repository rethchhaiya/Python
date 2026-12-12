import json
from pathlib import Path

data_file = Path(__file__).parent/"data"/"shipment.json"

def mainFeature() :
    print()
    print('1. Add New Shipment')
    print('2. View All Shipments')
    print('3. Search Shipment')
    print('4. Update Shipment Status')
    print('5. Calculate Delivery Cost')
    print('6. Delete Shipment')
    print('0. Exit')

def addNewShipment(new_shipment) :
    # read json file
    try :
        with open(data_file, 'r') as file :
            shipment = json.load(file)
    except(FileNotFoundError, json.JSONDecodeError) :
        shipment = "File is empty"
        return
    # modify the file
    shipment.append(new_shipment)

    # Write to file
    try :
        with open(data_file, 'w') as file :
            json.dump(shipment, file, indent = 4)
        print("file saved successfully!")
    except(FileNotFoundError, json.JSONDecodeError) :
        print("Can not add to file")
        return

def new_data() :

    tracking_id = input("Enter tracking id : ").strip()
    name = input("Enter customer name : ").strip()
    destination = input("Enter destinaion : ").strip()
    weight = input("Enter weight : ").strip()
    status = input("Enter status : ").strip()
    print()

    new_shipment = {
        "tracking_id" : tracking_id,
        "customer_name" : name,
        "destination" : destination,
        "weight" : weight,
        "status" : status
    }
    return new_shipment

def viewAllShipment() :

    with open(data_file, 'r') as file :
        shipment = json.load(file)
        for i in shipment :
            print(f"1.Id : {i['tracking_id']}")
            print(f"2.Name : {i['customer_name']}")
            print(f"3.Destination : {i['destination']}")
            print(f"4.Weight : {i['weight']}")
            print(f"5.Status : {i['status']}")
            print()


def searchShipment(id) :
    found = False
    try : 
        with open(data_file, 'r') as file :
            shipment = json.load(file)
        
        for i in shipment :
            if str(i.get("tracking_id")).lower() == id.lower() :
                print()
                print("-------Shipment found-----------")
                print(f"1.Id : {i['tracking_id']}")
                print(f"2.Name : {i['customer_name']}")
                print(f"3.Destination : {i['destination']}")
                print(f"4.Weight : {i['weight']}")
                print(f"5.Status : {i['status']}")
                print()
                found = True
        if not found :
            print()
            print(f"there is no shipment with id : {id}")
            print()
    except(FileNotFoundError, json.JSONDecodeError) :
        print("File not found")
        return

def updateShipment(id) :
    found = False
    try : 
        with open(data_file, "r") as file :
            shipment = json.load(file)
    except(FileNotFoundError, json.JSONDecodeError) : 
        print("File not found")
        return

    for i in shipment : 
        if str(i.get("tracking_id")).lower() == id.lower() : 
                print()
                print("-------Shipment found-----------")
                print(f"1.Id : {i['tracking_id']}")
                print(f"2.Name : {i['customer_name']}")
                print(f"3.Destination : {i['destination']}")
                print(f"4.Weight : {i['weight']}")
                print(f"5.Status : {i['status']}")
                print()

                updated_info = new_data()
                # i here is a reference of shipment
                i.update(updated_info)
                found = True
                break
                
    try :
        with open(data_file, "w") as file :
            json.dump(shipment, file, indent = 4)                        
            print("Saved file successful")
    except(FileNotFoundError, json.JSONDecodeError) :
        print("Can not save file")
        return    

    if not found :
            print()
            print(f"there is no shipment with id : {id}")
            print()

def calculate_delivery_cost(distance, weight, delivery_type) :
    base_fee = 2.00
    distance_fee = distance * 0.50
    weight_fee = weight * 0.50

    if delivery_type == "express" :
        extra_fee = 3.00
    else :
        extra_fee = 0.00
    
    total_cost = base_fee + distance_fee + weight_fee + extra_fee

    return total_cost

def delivery_cost() :
    distance = float(input("Enter distance(km): "))
    weight = float(input("Enter weight(kg): "))
    delivery_type = input("Delivery_type(Standard/express): ")

    cost = calculate_delivery_cost(distance, weight, delivery_type)

    print(f"Delivery cost: ${cost:.2f}")

def delete_shipment(id) :
    found = False
    try :
        with open(data_file, "r") as file :
            shipment = json.load(file)
    except(FileNotFoundError, json.JSONDecodeError) :
        print("Can not read file")
        return
    
    for i in shipment :
        if str(i.get('tracking_id')).lower() == str(id).lower() :
            shipment.remove(i)
            found = True
            break
    if found : 
        try :
            with open(data_file, 'w') as file :
                json.dump(shipment, file, indent = 4)
        except OSError :
            print("Can not save file")
    else :
        print(f"Shipment not found with id: {id}")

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



