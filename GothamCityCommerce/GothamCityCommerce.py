class Structure: #Base Class for all structure
    def __init__(self,name,location,capacity,inventory):
        self.name=name
        self.location=location
        self.capacity=capacity
        self.inventory=inventory
    
    def DisplayInfo(self):
        print("Location:",self.location)
        print("Capacity:",self.capacity)
        print("Inventory:",self.inventory)
        
    def WithdrawInventory(self,amount):
        if amount<=self.inventory:self.inventory-=amount; return True
        else: return False

class warehouse(Structure): #limit of warehouses=3
    def __init__(self,name,location,capacity,inventory,owner=None):
        super().__init__(name,location,capacity,inventory)
        self.sec_wareh_chain=set() # set of secondary Warehouses supplied by it's main warehouse, Maxlimit=5
        self.owner=owner

    def DisplayInfo(self):
        print("------- Warehouse Info -------")
        print(f"Warehouse Name: {self.name}")
        super().DisplayInfo()
        print(f"Owner: {self.owner}")
        print(f"Secondary WareHouses supplied by this Warehouse:{[SecWare.name for SecWare in self.sec_wareh_chain]}")
        print("--------------------------------")

    def AddSecondaryWarehouse(self,SecondaryWarehouse):
        if len(self.sec_wareh_chain)<5: self.sec_wareh_chain.add(SecondaryWarehouse)
        else: print("Limit of Secondary Warehouses reached for this Warehouse")
    
    def WithdrawInventory(self, amount):
        return super().WithdrawInventory(amount)

class SecondaryWarehouse(Structure):    #limit of Secondary warehouses per principal Warehouse=5
    def __init__(self,name,location,capacity,inventory,manager,supplied_by, time):
        super().__init__(name,location,capacity,inventory)
        self.manager=manager
        self.StoreChain=set() # set of stores supplied by it's secondary warehouse
        self.supplied_by=supplied_by.name
        self.time=time #time taken to receive supplies from main warehouse

    def DisplayInfo(self):
        print("------- Secondary Warehouse Info -------")
        print(f"Secondary Warehouse Name: {self.name}")
        print(f"Supplied by Warehouse: {self.supplied_by}")
        super().DisplayInfo()
        print(f"Time to receive supplies from main Warehouse: {self.time} Days")
        print(f"Manager: {self.manager}")
        print(f"Stores supplied by 2ndary Warehouse: {[store.name for store in self.StoreChain]}")
        print("----------------------------------------")
    
    def AddStore(self,Store):
        if len(self.StoreChain)<15: self.StoreChain.add(Store)
        else: print("Limit of Stores reached for this Secondary Warehouse")
    
    def WithdrawInventory(self, amount):
        return super().WithdrawInventory(amount)

class Store(Structure): #Limit of stores per Secondary warehouse=15
    def __init__(self,name,location,capacity,inventory,manager,supplied_by,store_type,time):
        super().__init__(name,location,capacity,inventory)
        self.manager=manager
        self.supplied_by=supplied_by.name
        self.store_type=store_type
        self.time=time #time taken to receive supplies from secondary warehouse

    def DisplayInfo(self):
        print("------- Store Info -------")
        print(f"Store Name: {self.name}")
        print(f"Store Type: {self.store_type}")
        print(f"Supplied by Secondary Warehouse: {self.supplied_by}")
        super().DisplayInfo()
        print(f"Time to receive supplies from 2ndary Warehouse: {self.time} Days")
        print(f"Manager: {self.manager}")
        print("--------------------------")
        
    def WithdrawInventory(self, amount):
        return super().WithdrawInventory(amount)

def main():
    PrincipalWarehouses=set() # set of principal warehouses in Gotham City, max limit=3     
#Functions

    
def CreateWarehouse(Warehouses):
    if len(Warehouses)==3:
        print("Limit of 3 Principal Warehouses reached in Gotham City. Cannot add more Warehouses.")
        return
    
    while True:
        print("Welcome to Gotham City's Warehouse Registration Portal!")
        name=CancelInput("Enter Warehouse Name: ")
        if name=="cancel": return
        if not NameCheck(name,Warehouses):continue
        else: name=name.capitalize(); break
    
    while True:
        Location=CancelInput("Enter Warehouse Location: ")
        if Location=="cancel": return
        if not CheckString(Location):continue
        else: Location=Location.capitalize(); break
    
    while True:
        capacity=CancelInputInt("Enter the capacity of inventory the Warehouse can hold: ")
        if capacity==-1: return
        elif capacity==None: continue
        else: break 

    while True:
        inventory=CancelInputInt("Enter the current inventory in the Warehouse: ")
        if inventory==-1: return
        elif inventory==None: continue
        elif inventory>capacity:
            print("Inventory cannot exceed capacity. Please enter a valid inventory amount.")
            continue
        else: break
    
    while True:
        owner=CancelInput("Enter the Owner of the Warehouse: ")
        if owner=="cancel": return
        elif not CheckString(owner): continue
        else: owner=owner.capitalize(); break 
    newWarehouse=warehouse(name,Location,capacity,inventory,owner)
    Warehouses.add(newWarehouse)

def CreateSecondaryWareHouse(Warehouses):
    while True:
        name=input("Where would you like to add the secondary warehouse?").strip().capitalize()
        selectedWarehouse=None
        for warehouse in Warehouses:
            if warehouse.name==name:
                if len(warehouse.sec_wareh_chain)==5:
                    print("Limit of 5 Secondary Warehouses reached in Gotham City. Cannot add more Secondary Warehouses.")
                    return
                selectedWarehouse=warehouse
                break 
        if not selectedWarehouse: print("The Principal Warehouse does not exist."); return
        else: break
    
    while True:
        name=CancelInput("Enter Secondary Warehouse Name: ")
        if name=="cancel": return
        if not NameCheck(name,selectedWarehouse.sec_wareh_chain):continue
        else: name=name.capitalize(); break
    
    while True:
        Location=CancelInput("Enter Secondary Warehouse Location: ")
        if Location=="cancel": return
        if not CheckString(Location):continue
        else: Location=Location.capitalize(); break

    while True:
        capacity=CancelInputInt("Enter the capacity of inventory the Secondary Warehouse can hold: ")
        if capacity==-1: return
        elif capacity==None: continue
        else: break

    while True:
        inventory=CancelInputInt("Enter the current inventory in the Secondary Warehouse: ")
        if inventory==-1: return
        elif inventory==None: continue
        elif inventory>capacity:
            print("Inventory cannot exceed capacity. Please enter a valid inventory amount.")
            continue
        else: break

    while True:
        manager=CancelInput("Enter the Manager of the Secondary Warehouse: ")
        if manager=="cancel": return
        elif not CheckString(manager): continue
        else: manager=manager.capitalize(); break

    while True:
        time=CancelInputInt("Enter the time taken (in days) to receive supplies from the main Warehouse: ")
        if time==-1: return
        elif time==None: continue
        else: break
    newSecondaryWarehouse=SecondaryWarehouse(name,Location,capacity,inventory,manager,selectedWarehouse,time)
    selectedWarehouse.AddSecondaryWarehouse(newSecondaryWarehouse)
    

def CancelInput(message):
    response=input(message).lower().strip()
    if response=="cancel":return "cancel"
    else: return response

def CancelInputInt(message):
    response=input(message).lower().strip()
    if response=="cancel":return -1
    elif not response.isdigit() or int(response)<0:
        print("Invalid input. Please enter a positive integer or 'cancel' to exit.")
        return None
    else: return int(response)

def NameCheck(name,structures):
    for char in name:
        if char.isdigit(): Dcount+=1
        if not char.isalnum() and not char.isspace(): Scount+=1
        if char.isspace():
            print ("Spaces are not allowed between names"); return False
    if Dcount<=1 and Scount<=3 and 10>=len(name)>3: 
        if name in structures.name:
            print(f"the Name '{name}' already exists. Please choose a different name.")
            return False
        return True
    else:
        print("Invalid Name. Name should be 4-10 characters long, with at most 1 digit and 3 special characters, and no spaces.")
        return False

def CheckString(Examine):
    for char in Examine:
        if char.isdigit() or not char.isletter() or char.isspace():
            print("Invalid Field. This Field should only contain alphabetic characters and no spaces.")
            return False
    return True

def Search2dWarehouse(name,Warehouses):
    for warehouse in Warehouses:
        for secWarehouse in warehouse.sec_wareh_chain:
            if name.capitalize()==secWarehouse.name:
                return secWarehouse
    return None