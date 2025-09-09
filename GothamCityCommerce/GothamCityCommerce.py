from rich.console import Console
console=Console()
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
    
    def Deposit(self,amount):
        if (self.inventory+amount)<=self.capacity:self.inventory+=amount; return self.inventory
        else: 
            diff=self.capacity-self.inventory
            self.inventory+=diff
            return (amount-diff)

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
        print(f"Secondary WareHouses supplied by this Warehouse: ")
        [print(f"- {Secware.name}") for Secware in self.sec_wareh_chain] if self.sec_wareh_chain else print("-","None")
        print("--------------------------------")

    def AddSecondaryWarehouse(self,SecondaryWarehouse):
        if len(self.sec_wareh_chain)<5: self.sec_wareh_chain.add(SecondaryWarehouse)
        else: print("Limit of Secondary Warehouses reached for this Warehouse")
    
    def WithdrawInventory(self, amount): return super().WithdrawInventory(amount)

    def Deposit(self,amount):return super().Deposit(amount)
    
    def RemoveSecondaryWarehouse(self,Warehouse): self.sec_wareh_chain.remove(Warehouse)

    def DisplayList(self):print(f"Secondary Warehouses supplied by {self.name}: ");[print(f"- {SecWare.name}")for SecWare in self.sec_wareh_chain] if self.sec_wareh_chain else print("- None")

class SecondaryWarehouse(Structure):    #limit of Secondary warehouses per principal Warehouse=5
    def __init__(self,name,location,capacity,inventory,manager,supplied_by, time):
        super().__init__(name,location,capacity,inventory)
        self.manager=manager
        self.StoreChain=set() # set of stores supplied by it's secondary warehouse
        self.supplied_by=supplied_by
        self.time=time #time taken to receive supplies from main warehouse

    def DisplayInfo(self):
        print("------- Secondary Warehouse Info -------")
        print(f"Secondary Warehouse Name: {self.name}")
        print(f"Supplied by Warehouse: {self.supplied_by.name}")
        super().DisplayInfo()
        print(f"Time to receive supplies from main Warehouse: {self.time} Days")
        print(f"Manager: {self.manager}")
        print(f"Stores supplied by 2ndary Warehouse: "); [print(f"- {store.name}") for store in self.StoreChain] if self.StoreChain else print("-","None")
        print("----------------------------------------")
    
    def AddStore(self,Store):
        if len(self.StoreChain)<15: self.StoreChain.add(Store)
        else: print("Limit of Stores reached for this Secondary Warehouse")
    
    def WithdrawInventory(self, amount): return super().WithdrawInventory(amount)

    def Deposit(self,amount):return super().Deposit(amount)

    def Restock(self): 
        if self.capacity>self.inventory:
            restock=self.capacity-self.inventory
            if self.supplied_by.WithdrawInventory(restock):self.Deposit(restock)
            else:
                self.Deposit(self.supplied_by.inventory)
                self.supplied_by.WithdrawInventory(self.supplied_by.inventory)
                

    def RemoveStore(self,Store): self.StoreChain.remove(Store)

    def DisplayList(self):print(f"Stores supplied by {self.name}: ");[print(f"- {Store.name}") for Store in self.StoreChain] if self.StoreChain else print("- None")
    
class Store(Structure): #Limit of stores per Secondary warehouse=15
    def __init__(self,name,location,capacity,inventory,manager,supplied_by,store_type,time,ShipTime):
        super().__init__(name,location,capacity,inventory)
        self.manager=manager
        self.supplied_by=supplied_by
        self.store_type=store_type
        self.time=time #time taken to receive supplies from secondary warehouse
        self.ShipTime=ShipTime
        self.sells=0

    def DisplayInfo(self):
        print("------- Store Info -------")
        print(f"Store Name: {self.name}")
        print(f"Store Type: {self.store_type}")
        print(f"Supplied by Secondary Warehouse: {self.supplied_by.name}")
        super().DisplayInfo()
        print(f"Time to receive supplies from 2ndary Warehouse: {self.time} Days")
        print(f"Shipping time to other cities: {self.ShipTime} Days")
        print(f"Manager: {self.manager}")
        print("--------------------------")
        
    def WithdrawInventory(self, amount): return super().WithdrawInventory(amount)

    def Deposit(self,amount):return super().Deposit(amount)

    def Restock(self):
        for i in range(2):
            if self.supplied_by.capacity>self.supplied_by.inventory:self.supplied_by.Restock()
            if self.capacity>self.inventory:
                restock=self.capacity-self.inventory
                if self.supplied_by.WithdrawInventory(restock):self.Deposit(restock)
                else:
                    self.Deposit(self.supplied_by.inventory)
                    self.supplied_by.WithdrawInventory(self.supplied_by.inventory)
            i+=1

def main():  
    PrincipalWarehouses=set() # set of principal warehouses in Gotham City, max limit=3 
    console.print("\n[blue]The Batcomputer Welcomes you to the Bat-secret Commerce Management System![/blue]\n")
    while True: #Main Menu of operations
        try:
            console.print("\n[bold purple]Bat-Menu[/bold purple]:\n[bold blue1]1. Warehouse Administration[/bold blue1]\n[bold bright_yellow]2. Secondary Warehouse Administration[/bold bright_yellow]")
            console.print("[bold bright_green]3. Store Administration[/bold bright_green]\n[bold cyan1]4. Buy Items[/bold cyan1]\n[bold bright_red]5. Exit[/bold bright_red]")
            choice=int(input("Choose an option: ").strip())
            match choice:
                case 1: Warehouse1And2SubMenu(PrincipalWarehouses,"Warehouse")
                case 2: Warehouse1And2SubMenu(PrincipalWarehouses,"Secondary Warehouse")
                case 3: StoreSubMenu(PrincipalWarehouses)
                case 4: Buy(PrincipalWarehouses)
                case 5: console.print("\nExiting Bat-Commerce Management System.Thank you and Goodbye!\n", style="bold blue"); break 
                case _: console.print("\nInvalid choice. Please select a valid option.", style="bold red")
        except ValueError:
            console.print("\nInvalid input. Please enter a number corresponding to the options.",style="bold red")

#Functions
'''
StructureType variable is used in various functions as it allows the function to be used with all structures on a versatile way
it is passed as a string parameter letting know which part of the logic needs to be executed, as depicted in the classes above,
the only Structure types are, 'Warehouse', 'Secondary Warehouse', 'Store', and its parent class 'structure'. However only the children classes 
are the ones passed as parameters, there is no function yet implemented that passes 'Structure' as a parameter.
'''

def Warehouse1And2SubMenu(Warehouses,StructureType): #optimize menu for Warehouses and Secondary warehouses
    message="in main Warehouse" if StructureType=="Secondary Warehouse" else ""
    while True:
        try:
            print(f"\n{StructureType} Bat-Menu:\n1. Create {StructureType} \n2. Display {StructureType} List {message}\n3. Display a determined {StructureType} info\n4. Delete {StructureType}\n5. Return to Main Menu")
            choice=int(input("Choose an option: ").strip())
            match choice:
                case 1:CreateWarehouse(Warehouses) if StructureType=="Warehouse" else CreateSecondaryWareHouse(Warehouses)
                case 2: 
                    if StructureType=="Warehouse":print("List of Principal Warehouses");[print(f"- {Warehouse.name}") for Warehouse in Warehouses] if Warehouses else print("- None")
                    else: DisplayList(Warehouses,"Secondary Warehouse")
                case 3: DisplayInfo(Warehouses,StructureType)
                case 4: Delete(Warehouses,StructureType)
                case 5: print("\nReturning to Main Bat-Menu"); break
        except ValueError:
            print("\nInvalid input. Please enter a number corresponding to the options.")
            continue

def StoreSubMenu(Warehouse): #Menu for Stores
    while True:
        try:
            print("\nStore Bat-Menu:\n1. Create Store \n2. Display Store List in Secondary Warehouse")
            print("3. Display determined Store info\n4. Delete Store\n5. Store with most sells in the country \n6. Return to Main Menu")
            choice=int(input("Choose an option: ").strip())
            match choice:
                case 1: CreateStore(Warehouse)
                case 2: DisplayList(Warehouse,"Store")
                case 3: DisplayInfo(Warehouse,"Store")
                case 4: Delete(Warehouse,"Store")
                case 5: MostSells(Warehouse)
                case 6: print("\nReturning to Main Bat-Menu"); break
        except ValueError:
            print("\nInvalid input. Please enter a number corresponding to the options.")
            continue

def Createstructure(StructureType,Warehouses,supplier=None): #function to super class to be able to use in all derived structures without needing to repeat code
    while True:
        name=CancelInput(f"\nEnter the Name of the {StructureType}: ")
        if name=="cancel": print("\nReturning to Main Bat-Menu");return
        if not NameCheck(name):continue
        structure=Search(name,Warehouses,StructureType)
        if structure: 
            print(f"\nThere is already a {StructureType} with the name '{name}' in the chain of commerce, We encourage you to use another name")
            continue
        else:name=name.title(); break
    Cities=["Gotham City","Bludhaven","Metropolis","Central City","Atlantis","Keystone City","Star City","Coast City","Fawcett City","Gateway City","Ivy Town","Smallville",
            "National City","Midway City","Themyscira","Happy Harbor","Blue Vally","Amnesty Bay","Dakota City"]
    while True: 
        print("\nPosible Locations:");[print(str(i+1)+")", Cities[i]) for i in range(len(Cities))]
        Location=CancelInput(f"\nEnter the Location of the {StructureType}: ")
        if Location=="cancel": print("\nReturning to Main Bat-Menu");return
        if not CheckString(Location):continue
        if Location.title() in Cities: Location=Location.title(); break
        else: print(f"\nThe Bat-computer does not reach Cities out of the country for now, Therefore '{Location.title()}' is not in its reach")

    while True:
        print(f"\nEnter the max capacity of inventory the {StructureType} can hold")
        capacity=CancelInputInt("Input will also be considered as current inventory: ")
        if capacity==-1: print("\nReturning to Main Bat-Menu");return
        elif capacity==None: continue
        elif supplier!=None and supplier.capacity<=capacity: print(f"The capacity of the new {StructureType} must be smaller than it's supplier '{supplier.name}'")
        else: break
    return Structure(name,Location,capacity,capacity)

def AskField(StructureType):  #Isolated questions that allow to be reusable in other parts of the this program
    filler="Principal Warehouse" if StructureType=="Secondary Warehouse" else "Store"
    while True:
        manager=CancelInput(f"\nEnter the Manager of the {StructureType}: ")
        if manager=="cancel": print("Returning to Main Bat-Menu");return None, None
        elif not CheckString(manager): continue
        else: manager=manager.title(); break
    
    while True:
        time=CancelInputInt(f"\nEnter the time taken (in days) to receive supplies from the {StructureType}: ")
        if time==-1: print("\nReturning to Main Bat-Menu");return None, None
        elif time==None: continue
        else: break

    return manager,time

def CreateWarehouse(Warehouses):
    if len(Warehouses)==3:
        print("\nLimit of 3 Principal Warehouses reached in Chain of commerce. Cannot add more Warehouses.")
        return
    print("\nYou can type 'cancel' at any prompt to exit the registration process.")
    print("\nWelcome to the Bat-computer's Warehouse Registration Portal!")
    structure=Createstructure("Warehouse",Warehouses) #Calls the Super class function 
    if not structure: return #means the user decided to cancel the operation which made "Create structure" return none and exit

    while True:
        owner=CancelInput("\nEnter the Owner of the Warehouse: ")
        if owner=="cancel": print("\nReturning to Main Bat-Menu");return
        elif not CheckString(owner): continue
        else: owner=owner.title(); break 

    Warehouses.add(warehouse(structure.name,structure.location,structure.capacity,structure.inventory,owner)) #Adding new warehouse to the Set

def AskTosearch(Warehouses,StructureType): #isolated lines that allow to be reusable in other parts of the program
    filler="Secondary Warehouse" if StructureType=="Warehouse" else "Store"
    while True:
        name=CancelInput(f"\nEnter the {StructureType}'s name that will supply the Items to the new {filler}: ")
        if name=="cancel": return None
        if structure:=Search(name,Warehouses,StructureType):return structure
        else: print(f"\nThe {StructureType} '{name}' was not found (Might not exist, please create it)")
         
def CreateSecondaryWareHouse(Warehouses): 
    if len(Warehouses)==0:
            print("\nNo Principal Warehouses exist. Please create a Principal Warehouse first.")
            return
    Warehouse=AskTosearch(Warehouses,"Warehouse") #Calss the function to Look for the main Warehouse
    if not Warehouse:return 
    if len(Warehouse.sec_wareh_chain)==5:
        print("\nLimit of 5 Secondary Warehouses reached in Chain of Commerce. Cannot add more Secondary Warehouses.")
        return
    print("\nYou can type 'cancel' at any prompt to exit the process")
    print("\nWelcome to the Bat-computer's Secondary Warehouse Registration Portal!")
    structure=Createstructure("Secondary Warehouse",Warehouses,Warehouse)
    if not structure: return
    manager,time=AskField("Secondary Warehouse") #After calling Super Class, calls Askfield to get the manager and time needed for initialization
    if not manager or not time: return

    newSecondaryWarehouse=SecondaryWarehouse(structure.name,structure.location,structure.capacity,structure.inventory,manager,Warehouse,time)
    Warehouse.AddSecondaryWarehouse(newSecondaryWarehouse) #Adds secondary warehouse to its corresponding set 
    
def CreateStore(Warehouses):
    SecWarehouse=AskTosearch(Warehouses,"Secondary Warehouse") #Calls the function to look for the main secondary warehouse
    if not SecWarehouse:return
    if len(SecWarehouse.StoreChain)==15:
        print(f"\nLimit of 15 Stores reached in in the Secondary Warehouse '{SecWarehouse.name}'. Cannot add more Stores.")
        return
    print("\nYou can type 'cancel' at any prompt to exit the registration process.")
    print("\nWelcome to the Bat-computer's Store Registration Portal!")

    structure=Createstructure("Store",Warehouses,SecWarehouse)
    if not structure: return
    manager,time=AskField("Store")
    if not manager or not time: return

    StoreTypes=["Electronics","Minerals","Infantry","Gadgets","Tools","Mechanical Parts","Technology","AI","Navigation Systems","Medical Supplies",
                "Consumables","Software And Digital Services"]
    
    while True:
        print("\nPosible Store Types");[print(str(i+1)+")",StoreTypes[i]) for i in range(len(StoreTypes))]
        store_type=CancelInput("\nEnter the type of Store: ")
        if store_type=="cancel":print("\nReturning to Main Bat-Menu"); return
        elif not CheckString(store_type): continue
        elif store_type.title() in StoreTypes:store_type=store_type.title(); break
        else: 
            print(f"Do not know the Store Type '{store_type.title()}'. the Bat-computer is unsure of it's relevance in keeping Gotham City or the country safe, Please Register a Better Store")
            continue

    while True:
        ShipTime=CancelInputInt("\nEnter the shipping time of the store: ")
        if ShipTime==-1:print("\nReturning to Main Bat-Menu"); return
        else: break

    newStore=Store(structure.name,structure.location,structure.capacity,structure.inventory,manager,SecWarehouse,store_type,time,ShipTime)
    SecWarehouse.AddStore(newStore) #Adds the new store to its corresponding set

def Delete(Warehouses,StructureType): #optimized function that allows to be used in all structures
    print("Deletion Process: You can type 'cancel' at any prompt to exit the deletion process.")
    while True:
        name=CancelInput(f"\nEnter the name of the {StructureType} you wish to remove: ")
        if name=="cancel": print("\nReturning to Main Bat-Menu"); return     
        Success=False
        if StructureType=="Warehouse": 
            if structure:=Search(name,Warehouses,"Warehouse"): Warehouses.remove(structure); Success=True
        elif StructureType=="Secondary Warehouse": 
            if structure:=Search(name,Warehouses,"Secondary Warehouse"): structure.supplied_by.RemoveSecondaryWarehouse(structure);Success=True
        else: 
            if structure:=Search(name,Warehouses,"Store"): structure.supplied_by.RemoveStore(structure);Success=True
        if Success:print(f"\nThe {StructureType} of name '{name.title()}' was succesfully removed"); return
        else:print(f"\nNo {StructureType} found with the name '{name.title()}' ({StructureType} Might not exist)."); continue
    
def DisplayInfo(Warehouses,structure_type): #Also allows versatility with all structures
    while True:
        name=CancelInput(f"\nEnter the name of the {structure_type} you wish to view: ")
        if name=="cancel": print("\nReturning to Main Bat-Menu"); return
        if structure:=Search(name,Warehouses,structure_type):structure.DisplayInfo(); break
        else: print(f"\nNo {structure_type} found with the name '{name.title()}' ({structure_type} might not exist).")

def DisplayList(Warehouses,StructureType):
    filler="Warehouse" if StructureType=="Secondary Warehouse" else "Secondary Warehouse"
    add="Principal" if StructureType=="Secondary Warehouse" else ""
    while True:
        name=CancelInput(f"enter the name of the {add} {filler} to view it's chain of supply: ")
        if name=="cancel":return 
        if structure:=Search(name,Warehouses,filler):structure.DisplayList(); return
        else: print(f"{name.title()} was not found (this {filler} it might not exist)")

def Buy(Warehouses):
    print("Ordering settings...")
    Cities=["Gotham City","Bludhaven","Metropolis","Central City","Atlantis","Keystone City","Star City","Coast City","Fawcett City","Gateway City","Ivy Town","Smallville",
            "National City","Midway City","Themyscira","Happy Harbor","Blue Vally","Amnesty Bay","Dakota City"]
    while True:
        print("\nCities available:");[print(str(i+1)+")", Cities[i]) for i in range(len(Cities))]
        city=CancelInput("\nEnter the city in which you'd like to receive the order: ")
        if city=="cancel":print("\nReturning to main Bat-Menu");return 
        elif city.title() in Cities:city=city.title(); break
        else: print("\nThe Batcomputer Cannot yet reach cities out of the country")

    while True:
        amount=CancelInputInt("\nEnter the amount of lego pieces you'd like to buy: ")
        if amount==-1:return None
        elif amount is None:continue
        else:break
    StoreTypes=["Electronics","Minerals","Infantry","Gadgets","Tools","Mechanical Parts","Technology","AI","Navigation Systems","Medical Supplies",
                "Consumables","Software And Digital Services"]
    while True:
        [print(str(i+1)+")",StoreTypes[i]) for i in range(len(StoreTypes))]
        order=CancelInput("\nWhat type of lego pieces you'd like to obtain?: ")
        if order=="cancel": print("\nReturning to main menu");return 
        elif order.title() in StoreTypes: order=order.title(); break
        else: print(f"No Store has '{order.title()}' type of lego pieces available in their storage"); continue

    ST={"BestCityStore":None,       "BestStore":None,       "BestTime":float('inf'),        "Best2ndCityChoice":None,           "B2CC":float('inf'),
        "Best2ndChoice":None,       "B2C":float('inf'),     "Best3rdCityChoice":None,        "B3CC":float('inf'),               "Best3rdChoice":None,       
        "B3C":float('inf')} #ST Aka 'Stores|Times'
    
    for warehouse in Warehouses:
        for Sec in warehouse.sec_wareh_chain:
            for store in Sec.StoreChain:
                if order!=store.store_type: continue
                if store.inventory>=amount: # Sufficient Storage
                    if store.location==city: ST["BestCityStore"]=store #BestOption
                    elif store.ShipTime<ST["BestTime"]: ST["BestStore"]=store;  ST["BestTime"]=store.ShipTime #Remote Store 

                SecChoiceInv=store.inventory+store.supplied_by.inventory
                if SecChoiceInv>=amount: #Help from Secondary warehouse
                    if store.location==city and store.time<ST["B2CC"]: ST["Best2ndCityChoice"]=store;     ST["B2CC"]=store.time #Best 2nd option
                    elif (store.time+store.ShipTime)<ST["B2C"]: ST["Best2ndChoice"]=store; ST["B2C"]=store.time+store.ShipTime #Best remote 2nd option

                ThirdChoiceInv=SecChoiceInv+store.supplied_by.supplied_by.inventory
                if ThirdChoiceInv>=amount:# Help from the complete supply chain
                    ThirdChoiceTime=store.time+store.ShipTime+store.supplied_by.time
                    if store.location==city and ThirdChoiceTime<ST["B3CC"]: ST["Best3rdCityChoice"]=store;   ST["B3CC"]=ThirdChoiceTime #Best 3rd Option
                    elif ThirdChoiceTime<ST["B3C"]: ST["Best3rdChoice"]=store; ST["B3C"]=ThirdChoiceTime #Best remote 3rd option

    WithdrawAndRestock(ST,amount,city,order)

def WithdrawAndRestock(ST,amount,city,order):
    receipt=""
    if ST["BestCityStore"] is not None:       
        ST["BestCityStore"].WithdrawInventory(amount);      ST["BestCityStore"].Restock();       ST["BestCityStore"].sells+=1
        receipt=f"Store: '{ST["BestCityStore"].name}'\n Amount: {amount} Lego Pieces\n Order Type: '{order}'\n Shipping Time: Inmediate\n Place:'{city}'"

    elif ST["BestStore"]is not None:
        ST["BestStore"].WithdrawInventory(amount);      ST["BestStore"].Restock();      ST["BestStore"].sells+=1
        receipt=f"Store: '{ST["BestStore"].name}'\n Amount: {amount} Lego Pieces\n Order Type: '{order}'\n Shipping Time: {ST["BestTime"]} Days\n Place:'{city}'"

    elif ST["Best2ndCityChoice"] is not None:
        inventory=ST["Best2ndCityChoice"].inventory;        ST["Best2ndCityChoice"].WithdrawInventory(inventory);       ST["Best2ndCityChoice"].Restock()
        remaining=amount-inventory;         ST["Best2ndCityChoice"].WithdrawInventory(remaining);       ST["Best2ndCityChoice"].Restock()
        ST["Best2ndCityChoice"].sells+=1;   
        receipt=f"Store: '{ST["Best2ndCityChoice"].name}'\n Support: '{ST["Best2ndCityChoice"].supplied_by.name}'"
        receipt+=f"\nAmount: {amount} Lego Pieces\n Order Type: '{order}'\n Shipping Time: {ST["B2CC"]} Days\n Place: '{city}'"

    elif ST["Best2ndChoice"] is not None:
        inventory=ST["Best2ndChoice"].inventory;     ST["Best2ndChoice"].WithdrawInventory(inventory); ST["Best2ndChoice"].Restock()
        remaining=amount-inventory;     ST["Best2ndChoice"].WithdrawInventory(remaining);       ST["Best2ndChoice"].Restock()
        ST["Best2ndChoice"].sells+=1;       
        receipt=f"Store: '{ST["Best2ndChoice"].name}'\n Support: '{ST["Best2ndChoice"].supplied_by.name}'"
        receipt+=f"\nAmount: {amount} Lego Pieces\n Order Type: '{order}'\n Shipping Time: {ST["B2C"]} Days\nPlace: '{city}'" 

    elif ST["Best3rdCityChoice"]is not None:
        store=ST["Best3rdCityChoice"];      SecondaryWarehouse=ST["Best3rdCityChoice"].supplied_by;     Warehouse=ST["Best3rdCityChoice"].supplied_by.supplied_by
        remaining=amount
        while store.capacity<remaining:
            current=store.inventory;        store.WithdrawInventory(store.inventory);       remaining-=current;            store.Restock() 
        store.WithdrawInventory(remaining); store.sells+=1 ; store.Restock()
        receipt=f"Store: '{store.name}'\n Support 1: '{SecondaryWarehouse.name}'  Support 2: '{Warehouse.name}'"
        receipt+=f"\nAmount: {amount} Lego Pieces\n Order Type: '{order}'\n Shipping Time: {ST["B3CC"]} Days\nPlace: '{city}'"

    elif ST["Best3rdChoice"] is not None:
        store=ST["Best3rdChoice"];      SecondaryWarehouse=ST["Best3rdChoice"].supplied_by;     Warehouse=ST["Best3rdChoice"].supplied_by.supplied_by
        remaining=amount
        while store.capacity<remaining:
            current=store.inventory;        store.WithdrawInventory(store.inventory);       remaining-=current;            store.Restock()       
        store.WithdrawInventory(remaining); store.sells+=1 ; store.Restock()
        receipt=f"Store: '{store.name}'\n Support 1: '{SecondaryWarehouse.name}'  Support 2: '{Warehouse.name}'"
        receipt+=f"\nAmount: {amount} Lego Pieces\n Order Type: '{order}'\n Shipping Time: {ST["B3C"]} Days\nPlace: '{city}'"

    else:print("None of the Structures in the country are able to satisfy the current order, please try again later..."); return
    print("----------receipt----------"); print(receipt);print("---------------------------")

def MostSells(Warehouses):
    OnfireStore=Store("Example","Gotham",10,10,"mimimi",None,"Any",3,1)
    for warehouse in Warehouses:
        for sec in warehouse.sec_wareh_chain:
            for store in sec.StoreChain:
                if store.sells>OnfireStore.sells: OnfireStore=store
    if OnfireStore.name!="Example":print(f"The Store {OnfireStore.name} is the one with most sells in the country with a total of {OnfireStore.sells} sells")
    else: print("No sells made yet")

def CancelInput(message): #Allows the user to go back in case of selecting an option bc of an incident or regret
    response=input(message).lower().strip()
    if response=="cancel":return "cancel"
    else: return response.capitalize()

def CancelInputInt(message): #Also allows the user to go back in case of selecting an invalid option this time validating integers
    response=input(message).lower().strip()
    if response=="cancel":return -1
    elif not response.isdigit() or int(response)<0:
        print("Invalid input. Please enter a positive integer or 'cancel' to exit.")
        return None
    else: return int(response)

def NameCheck(name): #Validate each of the name's structure, only accepting the input when the variables length are between 4 and 10,
    Dcount=0; Scount=0              #with a maximum of 1 special character and 3 digits
    for char in name:
        if char.isdigit(): Dcount+=1
        if not char.isalnum() and not char.isspace(): Scount+=1
        if char.isspace(): print ("Spaces are not allowed between names"); return False
    if Dcount<=3 and Scount<=1 and 10>=len(name)>3: return True
    else:
        print("Invalid Name. Name should be 4-10 characters long, with at most 3 digits and 1 special character, and no spaces.")
        return False

def CheckString(Examine): #Validates strings that are not prompted as Structures names, like Location, Owner and Manager
    if Examine=="":
        print("This Field cannot be empty. Please enter a valid input.")
        return False
    for char in Examine:
        if  not char.isalpha() and not char.isspace():
            print("Invalid Field. This Field should only contain alphabetic characters.")
            return False
    return True

def Search(name,structures,StructureType): #Versatile Function that allows to search all structures //made to replace distinct search functions
    for warehouse in structures:
        if StructureType=="Warehouse":
            if warehouse.name==name.capitalize(): return warehouse
        elif StructureType=="Secondary Warehouse" or StructureType=="Store":
            for SecWarehouse in warehouse.sec_wareh_chain:
                if StructureType=="Secondary Warehouse":
                    if SecWarehouse.name==name.capitalize():return SecWarehouse
                if StructureType=="Store":
                    for Store in SecWarehouse.StoreChain:
                        if name.capitalize()==Store.name:return Store
    return None

if __name__=="__main__":
    main()