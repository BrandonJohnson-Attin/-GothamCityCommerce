from rich.console import Console
from rich.table import Column, Table
from rich.text import Text
from rich.progress import track
from time import sleep

console=Console() #Instantiation of Rich Library's Console Class
class Structure: 
    def __init__(self,name,location,capacity,inventory):
        self.name=name
        self.location=location
        self.capacity=capacity
        self.inventory=inventory
    
    def DisplayInfo(self): #Will return it's info so that the DisplayInfo Methods in the childrens instances can format the table 
        name=(f"name: {self.name}","bold bright_green"); Location=(f"Location: {self.location}","bold blue1"); Capacity=(f"Capacity: {self.capacity}","bold magenta")
        Inventory=(f"Inventory: {self.inventory}","bold Cyan")
        return name,Location,Capacity,Inventory

    def WithdrawInventory(self,amount: int) -> bool:
        if amount<=self.inventory:self.inventory-=amount; return True
        else: return False
    
    def Deposit(self,amount: int) -> int:
        if (self.inventory+amount)<=self.capacity:self.inventory+=amount; return self.inventory
        else: #In case the amount is larger than the instance capacity it will only deposit the amount needed and will return the amount that could not be added
            diff=self.capacity-self.inventory
            self.inventory+=diff
            return (amount-diff)

class warehouse(Structure): #limit of warehouses=3
    def __init__(self,name,location,capacity,inventory,owner=None):
        super().__init__(name,location,capacity,inventory)
        self.sec_wareh_chain=set() # set of secondary Warehouses supplied by it's main warehouse, Maxlimit=5
        self.owner=owner

    def DisplayInfo(self): #Formatting of a table displaying the info of the Warehouse
        table=Table(Column(header="Warehouse Info",justify="center"),show_lines=True); name,Location,Capacity,Inventory=super().DisplayInfo()
        info=[name,Location,Capacity,Inventory,(f"Owner: {self.owner}","bold dark_green")]
        for label, color in info:
            table.add_row(Text(label,style=color))
        console.print(table)

        self.DisplayList()

    def AddSecondaryWarehouse(self,SecondaryWarehouse):
        if len(self.sec_wareh_chain)<5: self.sec_wareh_chain.add(SecondaryWarehouse)
        else: print("Limit of Secondary Warehouses reached for this Warehouse")
    
    def WithdrawInventory(self, amount: int): return super().WithdrawInventory(amount)

    def Deposit(self,amount: int):return super().Deposit(amount)
    
    def RemoveSecondaryWarehouse(self,Warehouse): self.sec_wareh_chain.remove(Warehouse)

    def DisplayList(self): FormatList(f"List of Secondary Warehouses Supplied by {self.name}",self.sec_wareh_chain)

class SecondaryWarehouse(Structure):    #limit of Secondary warehouses per principal Warehouse=5
    def __init__(self,name,location,capacity,inventory,manager,supplied_by, time):
        super().__init__(name,location,capacity,inventory)
        self.manager=manager
        self.StoreChain=set() # set of stores supplied by it's secondary warehouse
        self.supplied_by=supplied_by #pointer to the Principal warehouse
        self.time=time #time taken to receive supplies from main warehouse

    def DisplayInfo(self): #Formatting of 2ndary Warehouse table
        table=Table(Column(header="Secondary Warehouse Info", justify="center"),show_lines=True); name,location,capacity,inventory=super().DisplayInfo()
        info=[name,(f"Supplied by Warehouse: {self.supplied_by.name}","bold dark_red"),location,capacity,inventory,
              (f"Reception Time From Principal warehouse: {self.time} Days","bold light_sky_blue1"),(f"Manager: {self.manager}","bold dark_orange")]
        for label,color in info:
            table.add_row(Text(label,style=color))
        console.print(table)

        self.DisplayList()
    
    def AddStore(self,Store):
        if len(self.StoreChain)<15: self.StoreChain.add(Store)
        else: print("Limit of Stores reached for this Secondary Warehouse")
    
    def WithdrawInventory(self, amount): return super().WithdrawInventory(amount)

    def Deposit(self,amount):return super().Deposit(amount)

    def Restock(self): #restocks the Secondary warehouse's inventory with it's supplier's inventory (Principal Warehouse) after every transaction
        if self.capacity>self.inventory:
            restock=self.capacity-self.inventory
            if self.supplied_by.WithdrawInventory(restock):self.Deposit(restock)
            else:
                self.Deposit(self.supplied_by.inventory)
                self.supplied_by.WithdrawInventory(self.supplied_by.inventory)
                
    def RemoveStore(self,Store): self.StoreChain.remove(Store)

    def DisplayList(self): FormatList(f"Stores supplied by Secondary Warehouse {self.name}",self.StoreChain)
    
class Store(Structure): #Limit of stores per Secondary warehouse=15
    def __init__(self,name,location,capacity,inventory,manager,supplied_by,store_type,time,ShipTime):
        super().__init__(name,location,capacity,inventory)
        self.manager=manager
        self.supplied_by=supplied_by
        self.store_type=store_type
        self.time=time #time taken to receive supplies from secondary warehouse
        self.ShipTime=ShipTime #Time taken to ship orders to other cities
        self.sells=0

    def DisplayInfo(self): #Formats the table of the store's info
        table=Table(Column(header="Store Info",justify="center"),show_lines=True); name,location,capacity,inventory=super().DisplayInfo()
        info=[name,(f"Store Type: {self.store_type}","bold purple"),(f"Supplied by Secondary Warehouse: {self.supplied_by.name}","bold dark_red"),location,capacity,inventory,
              (f"Reception Time from Secondary Warehouse: {self.time} Days","bold light_sky_blue1"),(f"Shipping Time to other Cities: {self.ShipTime} Days","bold plum2"),
              (f"Manager: {self.manager}","bold indian_red1"),(f"Sells: {self.sells}","bold orchid1")]
        for label,color in info:
            table.add_row(Text(label,style=color))
        console.print(table)
        
    def WithdrawInventory(self, amount): return super().WithdrawInventory(amount)

    def Deposit(self,amount):return super().Deposit(amount)

    def Restock(self): #Restocks the Store's inventory with it's supplier's inventory (2ndary warehouse) and then calls it's supplier's method (Restock) for the same process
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
    console.print("\nThe Batcomputer Welcomes you to the Bat-Commerce Management System!\n",style="bold blue")
    console.print("\nLoading the program it will only take a couple seconds...",style="bold blue")
    ProgressBar(5,"Loading")
    while True: #Main Menu of operations
        try:
            console.print("\n[bold grey58]Bat-Menu[/bold grey58] :bat::\n[bold blue1]1. Warehouse Administration[/bold blue1] :castle:\n[bold bright_yellow]2. Secondary Warehouse Administration[/bold bright_yellow] :office:")
            console.print("[bold bright_green]3. Store Administration[/bold bright_green] :department_store:\n[bold cyan1]4. Buy Items[/bold cyan1] :dollar:\n[bold bright_red]5. Exit[/bold bright_red] :door:")
            choice=int(input("Choose an option: ").strip())
            match choice:
                case 1: Warehouse1And2SubMenu(PrincipalWarehouses,"Warehouse")
                case 2: Warehouse1And2SubMenu(PrincipalWarehouses,"Secondary Warehouse")
                case 3: StoreSubMenu(PrincipalWarehouses)
                case 4: Buy(PrincipalWarehouses)
                case 5: console.print("\nExiting Bat-Commerce Management System. Thank you and Goodbye!\n", style="bold blue"); ProgressBar(2,"Closing"); break 
                case _: console.print("\n:x: Invalid choice. Please select a valid option.", style="bold red")
        except ValueError:
            console.print("\n:x: Invalid input. Please enter a number corresponding to the options.",style="bold red")

'''
StructureType variable is used in various functions as it allows the function to be used with all structures on a versatile way
it is passed as a string parameter letting know which part of the logic needs to be executed, as depicted in the classes above,
the only Structure types are, 'Warehouse', 'Secondary Warehouse', 'Store', and its parent class 'structure'. However only the children classes 
are the ones passed as parameters, there is no function yet implemented that passes 'Structure' as a parameter.
'''

'''
Text Colors: if an uncommon bracket pattern is observed like [bold grey58] or [/bold grey58] it is just a way to format colors aswell as the type of font with Rich Library 
Emojis: if the following pattern is seen :bat: it is a way to depict emojis in the Rich Library 
'''

#Functions
def Warehouse1And2SubMenu(Warehouses: set,StructureType: str): #optimized menu for Warehouses and Secondary warehouse
    console.print(f"\nLoading [bold red]{StructureType}[/bold red] Sub-Menu",style="bold purple")
    ProgressBar(2,f"Loading")
    message="in main Warehouse" if StructureType=="Secondary Warehouse" else ""
    while True:
        try:
            console.print(f"\n[bold grey58]{StructureType} Bat-Menu :bat::[/bold grey58]\n[bold blue1]1. Create {StructureType}[/bold blue1] :construction_worker:")
            console.print(f"[bold bright_yellow]2. Display {StructureType} List {message} :page_with_curl:[/bold bright_yellow]\n[bold bright_green]3. Display a determined {StructureType} info[/bold bright_green] :glasses:")
            console.print(f"[bold cyan1]4. Delete {StructureType}[/bold cyan1] :wastebasket:\n[bold bright_red]5. Return to Main Menu[/bold bright_red] :door:")
            choice=int(input("Choose an option: ").strip())
            match choice:
                case 1:CreateWarehouse(Warehouses) if StructureType=="Warehouse" else CreateSecondaryWareHouse(Warehouses)
                case 2: FormatList("List of Warehouses",Warehouses) if StructureType=="Warehouse" else DisplayList(Warehouses,"Secondary Warehouse")
                case 3: DisplayInfo(Warehouses,StructureType)
                case 4: Delete(Warehouses,StructureType)
                case 5: console.print("\nReturning to Main Bat-Menu :running:",style="bold blue"); break
                case _:console.print("\n:x: Invalid Input please choose a valid option.",style="bold red")
        except ValueError:
            console.print("\n:x: Invalid input. Please enter a number corresponding to the options.",style="bold red")
            continue

def StoreSubMenu(Warehouse: set): #Menu for Stores
    console.print("\nLoading [bold red]Store[/bold red] Sub-Menu",style="bold purple")
    ProgressBar(2,"Loading")
    while True:
        try:
            console.print("\n[bold grey58]Store Bat-Menu:[/bold grey58] :bat:\n[bold blue1]1. Create Store [/bold blue1] :construction_worker:\n[bold bright_yellow]2. Display Store List in Secondary Warehouse[/bold bright_yellow] :page_with_curl:")
            console.print("[bold bright_green]3. Display determined Store info[/bold bright_green] :glasses:\n[bold cyan1]4. Delete Store[/bold cyan1] :wastebasket:\n[bold salmon1]5. Store with most sells in the country[/bold salmon1] :department_store:")
            console.print("[bold red]6. Exit[/bold red] :door:")
            choice=int(input("Choose an option: ").strip())
            match choice:
                case 1: CreateStore(Warehouse)
                case 2: DisplayList(Warehouse,"Store")
                case 3: DisplayInfo(Warehouse,"Store")
                case 4: Delete(Warehouse,"Store")
                case 5: MostSells(Warehouse)
                case 6: console.print("\nReturning to Main Bat-Menu :running:",style="bold blue"); break
                case _: console.print("\n:x: Invalid choice please choose a valid option",style="bold red")
        except ValueError:
            console.print("\n:x: Invalid input. Please enter a number corresponding to the options.",style="bold red")
            continue

def Createstructure(StructureType: str,Warehouses: set,supplier=None) -> Structure: #Creates a structure variable that will contain most of the instance objects inside the super class's children
    while True:
        name=CancelInput(f"\nEnter the Name of the {StructureType}: ")
        if name=="cancel": console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return
        if not NameCheck(name):continue
        structure=Search(name,Warehouses,StructureType)
        if structure: 
            console.print(f"\nThere is already a [bold red]{StructureType}[/bold red] with the name [bold red]'{name}'[/bold red] in the chain of commerce, We encourage you to use another name")
            continue
        else:name=name.title(); break

    Location=TF_City_StoreType(True,f"Enter the Location of the {StructureType}: ",Buy=False) #Calls function to get the Structures Location 
    if Location is None: return

    while True:
        print(f"\nEnter the max capacity of inventory the {StructureType} can hold")
        capacity=CancelInputInt("Input will also be considered as current inventory: ")
        if capacity==-1: console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return
        elif capacity==None: continue
        elif supplier!=None and supplier.capacity<=capacity: console.print(f"The [bold bright_green]capacity[/bold bright_green] of the new [bold red] {StructureType}[/bold red]  must be smaller than it's supplier [bold red] '{supplier.name}'[/bold red] ")
        else: break
    return Structure(name,Location,capacity,capacity)

def CreateWarehouse(Warehouses: set) -> warehouse:   
    if len(Warehouses)==3:
        console.print("\nLimit of 3 Principal Warehouses reached in Chain of commerce. Cannot add more Warehouses.",style="bold red")
        return
    console.print("\n[bold purple]Creation Process[/bold purple] :construction_worker:. You can type [bold bright_green]'cancel'[/bold bright_green] at any prompt to exit the registration process.")
    console.print("\nWelcome to the Bat-computer's Warehouse Registration Portal!",style="bold grey58")
    structure=Createstructure("Warehouse",Warehouses) #Calls the Super class function 
    if not structure: return #means the user decided to cancel the operation which made "Create structure" return none and exit

    while True:
        owner=CancelInput("\nEnter the Owner of the Warehouse: ")
        if owner=="cancel": console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return
        elif not CheckString(owner): continue
        else: owner=owner.title(); break 

    Warehouses.add(warehouse(structure.name,structure.location,structure.capacity,structure.inventory,owner)) #Adding new warehouse to the Set
    console.print(f"\nCreating Warehouse [bold bright_green]{structure.name}[/bold bright_green]",style="bold purple")
    ProgressBar(5,f"Creating")
    console.print(f"\nThe Warehouse {structure.name} was succesfully created :white_check_mark:", style="bold green1")
         
def CreateSecondaryWareHouse(Warehouses: set)->SecondaryWarehouse: 
    if len(Warehouses)==0:
            console.print("\nNo Principal Warehouses exist. Please create a Principal Warehouse first.",style="bold red")
            return
    Warehouse=AskTosearch(Warehouses,"Warehouse") #Calls the function to Look for the main Warehouse
    if not Warehouse:return 
    if len(Warehouse.sec_wareh_chain)==5:
        console.print(f"\nLimit of 5 Secondary Warehouses reached in Principal Warehouse [deep_pink1]'{Warehouse.name}'[/deep_pink1]. Cannot add more Secondary Warehouses.",style="bold red")
        return
    console.print("\n[bold purple]Creation Process[/bold purple] :construction_worker:. You can type 'cancel' at any prompt to exit the registration process.")
    console.print("\nWelcome to the Bat-computer's Secondary Warehouse Registration Portal!",style="bold grey58")

    structure=Createstructure("Secondary Warehouse",Warehouses,Warehouse)
    if not structure: return 
    manager,time=AskField("Secondary Warehouse") #After calling Super Class, calls Askfield to get the manager and time needed for initialization
    if not manager or not time: return

    newSecondaryWarehouse=SecondaryWarehouse(structure.name,structure.location,structure.capacity,structure.inventory,manager,Warehouse,time)
    Warehouse.AddSecondaryWarehouse(newSecondaryWarehouse) 
    console.print(f"\nCreating Secondary Warehouse [bold bright_green]{structure.name}[/bold bright_green]",style="bold purple")
    ProgressBar(5,"Creating")
    console.print(f"\nThe Secondary Warehouse {structure.name} was succesfully created in the Principal Warehouse {Warehouse.name} :white_check_mark:",style="bold green1")
    
def CreateStore(Warehouses: set)->Store:
    SecWarehouse=AskTosearch(Warehouses,"Secondary Warehouse") #Calls the function to look for the main secondary warehouse
    if not SecWarehouse:return 
    if len(SecWarehouse.StoreChain)==15:
        console.print(f"\nLimit of 15 Stores reached in in the Secondary Warehouse [deep_pink1]'{SecWarehouse.name}'[/deep_pink1]. Cannot add more Stores.",style="bold red")
        return
    console.print("\n[bold purple]Creation Process[/bold purple] :construction_worker:. You can type 'cancel' at any prompt to exit the registration process.")
    console.print("\nWelcome to the Bat-computer's Store Registration Portal!",style="bold grey58")

    structure=Createstructure("Store",Warehouses,SecWarehouse)
    if not structure: return
    manager,time=AskField("Store")
    if not manager or not time: return
    store_type=TF_City_StoreType(CityMode=False,message="Enter the Type of Store: ",Buy=False) 
    if store_type is None:return 

    while True:
        ShipTime=CancelInputInt("\nEnter the shipping time of the store: ")
        if ShipTime==-1:console.print("\nReturning to Main Bat-Menu :running:",style="bold blue"); return
        if ShipTime is None:continue
        else: break

    newStore=Store(structure.name,structure.location,structure.capacity,structure.inventory,manager,SecWarehouse,store_type,time,ShipTime)
    SecWarehouse.AddStore(newStore) #Adds the new store to its corresponding set
    console.print(f"Creating Store [bold bright_green]{structure.name}[/bold bright_green]",style="bold purple")
    ProgressBar(5,"Creating")
    console.print(f"\nThe Store {structure.name} was succesfully created in the Secondary Warehouse {SecWarehouse.name} :white_check_mark:",style="bold green1")

def Delete(Warehouses: set,StructureType: str): #optimized function that allows to be used in all structures
    console.print(":wastebasket: [bold red]Deletion Process:[/bold red] You can type 'cancel' to exit.")
    while True:
        name=CancelInput(f"\nEnter the name of the {StructureType} you wish to remove: ")
        if name=="cancel": console.print("\nReturning to Main Bat-Menu :running:",style="bold blue"); return     
        Success=False
        if StructureType=="Warehouse": 
            if structure:=Search(name,Warehouses,"Warehouse"):Warehouses.remove(structure);Success=True
        elif StructureType=="Secondary Warehouse": 
            if structure:=Search(name,Warehouses,"Secondary Warehouse"): structure.supplied_by.RemoveSecondaryWarehouse(structure);Success=True
        else: 
            if structure:=Search(name,Warehouses,"Store"): structure.supplied_by.RemoveStore(structure);Success=True
        if Success:
            console.print(f"Removing the [bold purple]{StructureType}[/bold purple] [bold bright_green]{name.title()}[/bold bright_green]...",style="bold red")
            ProgressBar(5,"Deleting")
            console.print(f"\nThe {StructureType} of name {name.title()} was succesfully removed :white_check_mark:",style="bold green1"); return
        else:console.print(f"\nNo [bold red]{StructureType}[/bold red] found with the name [bold red]'{name.title()}'[/bold red] ([bold red]{StructureType}[/bold red] Might not exist)."); continue

def Buy(Warehouses:set):
    console.print("\n[bold purple]Ordering Process[/bold purple]. You can type 'cancel' at any prompt to exit the process.")
    console.print("\nOrdering settings... :computer:", style="bold grey58")
    
    city=TF_City_StoreType(CityMode=True,message="Enter the City in which you'd like to receive the order: ",Buy=False) #Gets Location to ship the order
    if city is None:return 

    while True:
        amount=CancelInputInt("\nEnter the amount of lego pieces you'd like to buy: ")
        if amount==-1:console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return None
        elif amount is None: console.print("The amount of lego pieces must be known in order to ship it",style="bold red");continue
        else:break

    order=TF_City_StoreType(CityMode=False,message="what type of lego pieces you'd like to obtain: ",Buy=True) #Gets the Storetype to know wich sort of Lego Pieces are wanted,
    if order is None: return                                                                                        #the argument Buy=True indicates the type of transaction

    ST={"BestCityStore":None,       "BestStore":None,       "BestTime":float('inf'),        "Best2ndCityChoice":None,           "B2CC":float('inf'),
        "Best2ndChoice":None,       "B2C":float('inf'),     "Best3rdCityChoice":None,        "B3CC":float('inf'),               "Best3rdChoice":None,       
        "B3C":float('inf')} #ST Aka 'Stores|Times', Contanis Posible store options and the sum of times of shipping in case the order is large enough to need help
                            #From Secondary warehouses or Principal warehouses 
    '''
    will go through each one of the stores in all Secondary warehouses and all Principal Warehouses analizing the stores based on its current inventory.
    With the help of a Dictionary it will categorize it into Best [Options, 2nd Options, 3rd options] and simultaneously divide it into Local and Foreign Stores, 
    The Local stores will always be considered first in order to do the transaction, the foreign Stores will be considered last. 
    A local store is denominated like that if the user's City input is the same as the location of the store. it will then pass the location, the amount wanted and
    the Dictionary to the Function WithdrawAndRestock to go through the transaction  
    '''
    for warehouse in Warehouses:
        for Sec in warehouse.sec_wareh_chain:
            for store in Sec.StoreChain:
                if order!=store.store_type: continue 
                if store.inventory>=amount: # Sufficient Storage
                    if store.location==city: ST["BestCityStore"]=store #BestOption
                    elif store.ShipTime<ST["BestTime"]: ST["BestStore"]=store;  ST["BestTime"]=store.ShipTime #Foreign Store 

                SecChoiceInv=store.inventory+store.supplied_by.inventory #Help from Secondary warehouse, sum of it's inventory and the store's inventory
                if SecChoiceInv>=amount: 
                    if store.location==city and store.time<ST["B2CC"]: ST["Best2ndCityChoice"]=store;     ST["B2CC"]=store.time #Best 2nd option
                    elif (store.time+store.ShipTime)<ST["B2C"]: ST["Best2ndChoice"]=store; ST["B2C"]=store.time+store.ShipTime #Best Foreign 2nd option

                ThirdChoiceInv=SecChoiceInv+store.supplied_by.supplied_by.inventory #Help from complete supply chain, sum of all it's inventories
                if ThirdChoiceInv>=amount:
                    ThirdChoiceTime=store.time+store.ShipTime+store.supplied_by.time #Total of Shipping time 
                    if store.location==city and ThirdChoiceTime<ST["B3CC"]: ST["Best3rdCityChoice"]=store;   ST["B3CC"]=ThirdChoiceTime #Best 3rd Option
                    elif ThirdChoiceTime<ST["B3C"]: ST["Best3rdChoice"]=store; ST["B3C"]=ThirdChoiceTime #Best Foreign 3rd option

    WithdrawAndRestock(ST,amount,city,order) #2nd part (Transaction)

def WithdrawAndRestock(ST: dict,amount: int,city: str,order: str): #Will analyze all the Dict Options in order of Importance, will make the transaction, restock the sec Warehouse and store and generate a receipt
    #1st Options, No need of support from the Secondary Warehouse
    if ST["BestCityStore"] is not None:       
        ST["BestCityStore"].WithdrawInventory(amount);      ST["BestCityStore"].Restock();       ST["BestCityStore"].sells+=1
        Info=[(f"Store: {ST["BestCityStore"].name}","bold bright_green"),(f"Amount: {amount} Lego Pieces","bold blue1"),(f"Order Type: {order}","bold red1"),
              (f"Shipping Time: Inmediate","bold gold3"),(f"Local: {city}","bold purple")]

    elif ST["BestStore"]is not None:
        ST["BestStore"].WithdrawInventory(amount);      ST["BestStore"].Restock();      ST["BestStore"].sells+=1
        Info=[(f"Store: {ST["BestStore"].name}","bold bright_green"),(f"Amount: {amount} Lego Pieces","bold blue1"),(f"Order Type: {order}","bold red1"),
              (f"Shipping Time: {ST["BestTime"]} Days","bold gold3"),(f"Shipping from-to: {ST["BestStore"].location} ---> {city}","bold purple")]

    #2nd Options, Support from The Secondary Warehouse
    elif ST["Best2ndCityChoice"] is not None:
        inventory=ST["Best2ndCityChoice"].inventory;        ST["Best2ndCityChoice"].WithdrawInventory(inventory);       ST["Best2ndCityChoice"].Restock()
        remaining=amount-inventory;         ST["Best2ndCityChoice"].WithdrawInventory(remaining);       ST["Best2ndCityChoice"].Restock()
        ST["Best2ndCityChoice"].sells+=1;
        Info=[(f"Store: {ST["Best2ndCityChoice"].name}","bold bright_green"),(f"Support: {ST["Best2ndCityChoice"].supplied_by.name}","bold dark_red"),
              (f"Amount: {amount} Lego Pieces","bold blue1"),(f"Order Type: {order}","bold red1"),(f"Shipping Time: {ST["B2CC"]} Days","bold gold3"),
              (f"Local: {ST["Best2ndCityChoice"].location}","bold purple")]

    elif ST["Best2ndChoice"] is not None:
        inventory=ST["Best2ndChoice"].inventory;     ST["Best2ndChoice"].WithdrawInventory(inventory); ST["Best2ndChoice"].Restock()
        remaining=amount-inventory;     ST["Best2ndChoice"].WithdrawInventory(remaining);       ST["Best2ndChoice"].Restock()
        ST["Best2ndChoice"].sells+=1;
        Info=[(f"Store: {ST["Best2ndChoice"].name}","bold bright_green"),(f"Support: {ST["Best2ndChoice"].supplied_by.name}","bold dark_red"),
              (f"Amount: {amount} Lego Pieces","bold blue1"),(f"Order Type: {order}","bold red1"),(f"Shipping Time: {ST["B2C"]} Days","bold gold3"),
              (f"Shipping from-to: {ST["Best2ndChoice"].location} ---> {city}","bold purple")]       

    #3rd Options, Support from full Supply Chain
    elif ST["Best3rdCityChoice"]is not None:
        store=ST["Best3rdCityChoice"];      SecondaryWarehouse=ST["Best3rdCityChoice"].supplied_by;     Warehouse=ST["Best3rdCityChoice"].supplied_by.supplied_by
        remaining=amount
        while store.capacity<remaining: #Withdraws and Restocks the Store's inventory until the remaining is small enough for the store to handle it itself 
            current=store.inventory;        store.WithdrawInventory(store.inventory);       remaining-=current;            store.Restock() 
        store.WithdrawInventory(remaining); store.sells+=1 ; store.Restock()
        Info=[(f"Store: {store.name}","bold bright_green"),(f"Support 1: {SecondaryWarehouse.name}","bold dark_red"),(f"Support 2: {Warehouse.name}","bold dark_khaki"),
              (f"Amount: {amount} Lego Pieces","bold blue1"),(f"Order Type: {order}","bold red1"),(f"Shipping Time: {ST["B3CC"]} Days","bold gold3"),(f"Local: {store.location}","bold purple")]    

    elif ST["Best3rdChoice"] is not None:
        store=ST["Best3rdChoice"];      SecondaryWarehouse=ST["Best3rdChoice"].supplied_by;     Warehouse=ST["Best3rdChoice"].supplied_by.supplied_by
        remaining=amount
        while store.capacity<remaining:
            current=store.inventory;        store.WithdrawInventory(store.inventory);       remaining-=current;            store.Restock()       
        store.WithdrawInventory(remaining); store.sells+=1 ; store.Restock()
        Info=[(f"Store: {store.name}","bold bright_green"),(f"Support 1: {SecondaryWarehouse.name}","bold dark_red"),(f"Support 2: {Warehouse.name}","bold dark_khaki"),
               (f"Amount: {amount} Lego Pieces","bold blue1"),(f"Order Type: {order}","bold red1"),(f"Shipping Time: {ST["B3C"]} Days","bold gold3"),
               (f"Shipping from-to: {ST["Best3rdChoice"].location} ---> {city}","bold purple")]

    else:console.print("\nNone of the Structures in the country are able to satisfy the current order, please try again later... :cry:",style="blue"); return
    print();        ProgressBar(3,"Processing order");       ProgressBar(2,"Generating Receipt")
    table=Table(Column(header="Receipt",justify="center"),show_lines=True)#Formatting of the receipt
    for label,color in Info: #Generation of receipt
        table.add_row(Text(label,style=color))
    print();console.print(table)
    console.print("\nThe Transaction was succesful :white_check_mark:!",style="bold green1")

def ProgressBar(Time: int,Description: str):
    for _ in track(range(Time),description=Description):
        sleep(1)    

def DisplayInfo(Warehouses: set,structure_type: str):
    print("You can type 'cancel to exit the process")
    while True:
        name=CancelInput(f"\nEnter the name of the {structure_type} you wish to view: ")
        if name=="cancel": console.print("\nReturning to Main Bat-Menu :running:",style="bold blue"); return
        if structure:=Search(name,Warehouses,structure_type):structure.DisplayInfo(); break
        else: console.print(f"\nNo [bold red]{structure_type}[/bold red] found with the name [bold red]'{name.title()}'[/bold red] ([bold red]{structure_type}[/bold red] Might not exist)."); continue

def DisplayList(Warehouses: set,StructureType: str):
    filler="Warehouse" if StructureType=="Secondary Warehouse" else "Secondary Warehouse"
    add="Principal" if StructureType=="Secondary Warehouse" else ""
    print("You can type 'cancel to exit the process")
    while True:
        name=CancelInput(f"\nEnter the name of the {add} {filler} to view it's chain of supply: ")
        if name=="cancel":return 
        if structure:=Search(name,Warehouses,filler):structure.DisplayList(); return
        else: console.print(f"\nNo [bold red]{filler}[/bold red] found with the name [bold red]'{name.title()}'[/bold red] ([bold red]{filler}[/bold red] Might not exist)."); continue

def MostSells(Warehouses: set):
    OnfireStore=Store("Example","Gotham",10,10,"mimimi",None,"Any",3,1)
    for warehouse in Warehouses:
        for sec in warehouse.sec_wareh_chain:
            for store in sec.StoreChain:
                if store.sells>OnfireStore.sells: OnfireStore=store
    if OnfireStore.name!="Example":
        print();    ProgressBar(2,"Searching")
        console.print(f"\nThe Store [bold green1]{OnfireStore.name}[/bold green1] is the one with most sells in the country with a total of [bold green1]{OnfireStore.sells} sells[/bold green1] :dollar:")
    else: console.print("\nNo sells made yet :thumbs_down:",style="bold red")

def AskField(StructureType: str):  #Isolated questions that allow to be reused in other parts of this program
    filler="Principal Warehouse" if StructureType=="Secondary Warehouse" else "Store" #REVIEW THIS  
    while True:
        manager=CancelInput(f"\nEnter the Manager of the {StructureType}: ")
        if manager=="cancel": console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return None, None
        elif not CheckString(manager): continue
        else: manager=manager.title(); break
    
    while True:
        time=CancelInputInt(f"\nEnter the time taken (in days) to receive supplies from the {filler}: ")
        if time==-1: console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return None, None
        elif time==None: continue
        else: break

    return manager,time

def AskTosearch(Warehouses: set,StructureType: str): #Gets the name of the structure type in question and later searches it
    filler="Secondary Warehouse" if StructureType=="Warehouse" else "Store"
    while True:
        name=CancelInput(f"\nEnter the {StructureType}'s name that will supply the Items to the new {filler}: ")
        if name=="cancel": return None #Will result in cancelling this process and the process in which this function was needed aswell 
        if structure:=Search(name,Warehouses,StructureType):return structure
        else: console.print(f"\nThe [bold red]{StructureType} {name}[/bold red] was [bold red]not found[/bold red] ([bold red]{StructureType}[/bold red] Might not exist, please create it)")

def CancelInput(message: str) ->str: #Allows the user to cancel the process in case of an incident or regret
    response=input(message).lower().strip()
    if response=="cancel":return "cancel"
    else: return response.capitalize()

def CancelInputInt(message: str)->int: #Allows the user to cancel the process in case of an incident or regret while also validating int inputs
    response=input(message).lower().strip()
    if response=="cancel":return -1
    elif not response.isdigit() or int(response)<0:
        console.print(":x:[bold red] Invalid input. [/bold red] Please enter a [bold bright_green] positive integer[/bold bright_green] or 'cancel' to exit.")
        return None
    else: return int(response)

def TF_City_StoreType(CityMode: bool,message: str,Buy: bool)->str: #contains a list of available locations in the country aswell as the important storetypes, validates user input and returns it 
    Cities=[("Gotham City","bold grey58"),("Bludhaven","bold blue1"),("Metropolis","bold red"),("Central City","bold dark_orange"),("Atlantis","bold yellow1"),("Keystone City","bold green1"),
            ("Star City","bold dark_cyan"),("Coast City","bold light_yellow3"),("Fawcett City","bold purple"),("Gateway City","bold cyan1"),("Ivy Town","bold hot_pink"),("Smallville","bold orchid"),
            ("National City","bold magenta3"),("Midway City","bold dark_turquoise"),("Themyscira","bold dark_red"),("Happy Harbor","bold aquamarine1"),("Blue Vally","bold pale_turquoise1"),
            ("Amnesty Bay","bold misty_rose1"),("Dakota City","bold cornsilk1")]

    StoreTypes=[("Electronics","bold grey50"),("Minerals","bold gold3"),("Infantry","bold red1"),("Gadgets","bold dark_red"),("Tools","bold cyan2"),("Mechanical Parts","bold steel_blue"),
                ("Technology","bold light_slate_blue"),("Navigation Systems","bold aquamarine1"),("Medical Supplies","bold grey100"),("Consumables","bold navajo_white1"),("Software And Digital Services","bold plum1")]
    
    if CityMode: Arr=Cities; Title="Posible Locations"
    elif Buy: Arr=StoreTypes; Title="Store Types available"
    else: Arr=StoreTypes;Title="Store Types available"
    
    table=Table(Column(header=Title, justify="center"),show_lines=True) #Formatting of Table
    for City_or_Type, style in Arr:
        Row=Text(City_or_Type,style)
        table.add_row(Row)
    
    while True: 
        console.print(table)
        Field=CancelInput(f"\n{message}")
        if Field=="cancel": console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return None
        if not CheckString(Field):continue
        Found=False
        for i in range(len(Arr)):
            if Field.title()==Arr[i][0]: Found=True
        if Found:Field=Field.title();return Field
        else:
            if CityMode: Error=f"The Bat-computer does not reach Cities out of the country for now, Therefore [bold red]'{Field.title()}'[/bold red] is not in its reach"
            elif Buy: Error=f"No Store has [bold red]'{Field.title()}'[/bold red] type of lego pieces available in their storage"
            else:Error=f"Do not know the Store Type [bold red]'{Field.title()}'[/bold red]. the Bat-computer is unsure of it's relevance in keeping Gotham City or the country safe, Please Register a Better Store"
            console.print(f"\n{Error}")

def FormatList(header: str,Arr: list):
    print()
    List=Table(Column(header=header,justify="center"),show_lines=True)
    if Arr:
        for _ in Arr:
            List.add_row(Text(_.name,style="bold bright_green"))
    else: List.add_row(Text("None",style="bold red1"))
    console.print(List)

def NameCheck(name: str)->bool: #Validate each of the name's structure, only accepting the input when the variable's length is between 4 and 10,
    Dcount=0; Scount=0              #with a maximum of 1 special character and 3 digits
    for char in name:
        if char.isdigit(): Dcount+=1
        if not char.isalnum() and not char.isspace(): Scount+=1
        if char.isspace(): console.print ("[bold red]Spaces [/bold red]are not allowed between names"); return False
    if Dcount<=3 and Scount<=1 and 10>=len(name)>3: return True
    else:
        console.print(":x: Invalid Name. Name should be 4-10 characters long, with at most 3 digits and 1 special character, and no spaces.", style="bold red")
        return False

def CheckString(Examine: str)->bool: #Validates strings that are not prompted as Structures names, like Location, Owner and Manager
    if Examine=="":
        console.print(":x: This Field cannot be empty. Please enter a valid input.",style="bold red")
        return False
    for char in Examine:
        if  not char.isalpha() and not char.isspace():
            console.print(":x: [bold red]Invalid Field.[/bold red] This Field should only contain [bold purple]alphabetic characters.[/bold purple]")
            return False
    return True

def Search(name: str,structures: set,StructureType: str): #Versatile Function that allows to search all structures //made to replace distinct search functions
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