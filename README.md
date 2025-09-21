# <Center>🦇 Gotham City Commerce 🦇 </Center>
## Description
A DC Comics-Batman themed **Supply chain and inventory management System**. That adapts the workflow of **real life Stores and Supermarkets to the DC Comics Universe**. The system manages a Supply chain (that could be located in multiples cities of the DC Universe) of Principal Warehouses, Secondary warehouses and Stores to allow the user (Batman) to register and create the structures listed above, aswell to delete them and buy Lego pieces from a determined store. It Has interactive menus, progress bars and an improved text display, that helps Batman with the visualization of each step needed in order to perform the tasks desired. 

**User Interface example**
![alt text](screenshots/UI.png)

**Video of Code Execution**  
you can find it in: [Gotham City Commerce](https://youtu.be/4tX6bxCoMdE)
## Features
- **Structure Management:** Create and Delete Principal Warehouses, Secondary Warehouses and Stores

- **Purchase System:** Looks after the Best Store candidate in the DC Universe to perform the transaction and get Batman's order in the least amount of time 

- **Inventory Control:** After each transaction the structures are able to restock their inventories to be able to keep satisfying Batman's request

- **Interactive UI:** Themed menus and visual displays

## Project Structure
### GothamCityCommerce.py
This file Contains all of the Logic necessary to run the program aswell as all of the Functions needed to display the UI.

#### **Class Hierarchy** 
**Object Oriented Programming** design implemented at the top of the file with a base class **structure** and specialized  (**warehouse**, **Secondary warehouse** and **Store**) sub-classes that derive from it.

##### **How it works**
At the Start of the program an empty **Set of Principal warehouses is initilized** (max 3) in all the country (DC Universe). The class Principal warehouse has an atribute (**self.sec_wareh_chain**) that happens to be a **set of Secondary warehouses** (max 5 per Principal warehouses depicting the amount of Secondary warehouses, that a determined Principal warehouse is able to supply), and to get to the last tier of the Supply Chain the Secondary warehouse class has another atribute (**self.StoreChain**) that also happens to be a **set of Stores** (max 15, this time depicting the amount of Stores that a Secondary Warehouse is able to supply). Since the set is initialized empty, the **User will have to** register a Warehouse, Secondary warehouse and store to be able to use the other features previously listed.  

Visual Representation
``` st
Warehouse  (max 3)  
|---->Secondary Warehouse  (max 5)   
|---------> Store (max 15)
```

#### **Functionality**

##### **Creation type Functions**
Right after the classes all the functions are listed in order of importance. First the Main menus can be found and later all the main features earlier discussed will be there. Design wise The approach taken was to implement a Createstructure function that returns a structure object with the general atributes that the children instances would need, so that later that Function can be called in order to create the Warehouses, Secondary warehouses and Stores and customize them with the aditional and unique atributes of each of the classes in their specialized function.

Example (Part of the actual code was deleted from the example, this is the essence of what's being tried to explain)

``` python
def CreateWarehouse(Warehouses: set) -> warehouse:  
  
  structure=Createstructure("Warehouse",Warehouses)
  if not structure: return #means the user decided to cancel the operation which made "Create structure"    	return none and exit

  while True:
       owner=CancelInput("\nEnter the Owner of the Warehouse: ")
       if owner=="cancel": 
            console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return      		
       elif not CheckString(owner): continue
       else: owner=owner.title(); break 

  Warehouses.add(warehouse(structure.name,structure.location,structure.capacity,structure.inventory,owner)) 	#Adding new warehouse to the Set
```
the while true loop was also shown to paint the picture of how **Create Structure** prompts the the user for it's input 

##### **Delete Function**
As it is implied in the name, its sole job is to delete a structure, no matter which type it is, it's **implementation allows to delete all types of structures implemented**. Delete takes as parameter the set of principal warehouses and a str argument StructureType. This additional argument, tells the function which type of structure is going to delete. the argument has got to have one of the following values ["warehouse","Secondary warehouse","Store"]. That way it will know which code to execute. When called, the function will ask the user to type the name of the structure to delete, and will look for the structure in the whole system if found will proceed with the deletion.

Example Code 

```python
def Delete(Warehouses: set,StructureType: str): #optimized function that allows to be used in all structures
    console.print(":wastebasket: [bold red]Deletion Process:[/bold red] You can type 'cancel' to exit.")
    while True:
        name=CancelInput(f"\nEnter the name of the {StructureType} you wish to remove: ")
        if name=="cancel": console.print("\nReturning to Main Bat-Menu :running:",style="bold blue"); return     
        Success=False
        if StructureType=="Warehouse": 
            if structure:=Search(name,Warehouses,"Warehouse"):
                Warehouses.remove(structure);
                Success=True
        elif StructureType=="Secondary Warehouse": 
            if structure:=Search(name,Warehouses,"Secondary Warehouse"):        
                structure.supplied_by.RemoveSecondaryWarehouse(structure)
                Success=True
        else: 
            if structure:=Search(name,Warehouses,"Store"): 
                structure.supplied_by.RemoveStore(structure)
                Success=True
        if Success:
            console.print(f"Removing the [bold purple]{StructureType}[/bold purple] [bold bright_green]{name.title()}[/bold bright_green]...",style="bold red")
            ProgressBar(5,"Deleting")
            console.print(f"\nThe {StructureType} of name {name.title()} was succesfully removed :white_check_mark:",style="bold green1"); return

        else:
            console.print(f"\nNo [bold red]{StructureType}[/bold red] found with the name [bold red]'{name.title()}'[/bold red] ([bold red]{StructureType}[/bold red] Might not exist)."); continue
```
##### **Purchase functionality**
This represents the most complex part of the System. It starts off with the **Buy** Function, Which prompts the user for 3 infos:

1)   city in which the Lego Pieces will be shipped to
2)   amount of Lego Pieces that Batman Wants
3)   type of lego Pieces that Batman is asking for

After receiving that information it will start to look inside each Principal warehouse looking into its chain of supply searching and analizing the stores based on its current inventory. With the help of a Dictionary it will categorize it into Best [Options, 2nd Options, 3rd options] and simultaneously divide it into Local and Foreign Stores, **The Local stores will always be considered first in order to do the transaction, the foreign Stores will be considered last. A local store is denominated like that if the user's City input is the same as the location of the store**. it will then pass the location, the amount wanted and the Dictionary to the Function **WithdrawAndRestock** to go through the transaction.

``` python
def Buy(Warehouses:set):
for warehouse in Warehouses:
        for Sec in warehouse.sec_wareh_chain:
            for store in Sec.StoreChain:
                if order!=store.store_type: continue 
                if store.inventory>=amount: # Sufficient Storage
                    if store.location==city: 
                        ST["BestCityStore"]=store #BestOption
                    elif store.ShipTime<ST["BestTime"]: 
                        ST["BestStore"]=store  
                        ST["BestTime"]=store.ShipTime #Foreign Store 

                SecChoiceInv=store.inventory+store.supplied_by.inventory #Help from Secondary warehouse, sum of it's inventory and the store's inventory
                if SecChoiceInv>=amount: 
                    if store.location==city and store.time<ST["B2CC"]: 
                        ST["Best2ndCityChoice"]=store
                        ST["B2CC"]=store.time #Best 2nd option
                    elif (store.time+store.ShipTime)<ST["B2C"]: 
                        ST["Best2ndChoice"]=store
                        ST["B2C"]=store.time+store.ShipTime #Best Foreign 2nd option

                ThirdChoiceInv=SecChoiceInv+store.supplied_by.supplied_by.inventory #Help from complete supply chain, sum of all it's inventories
                if ThirdChoiceInv>=amount:
                    ThirdChoiceTime=store.time+store.ShipTime+store.supplied_by.time #Total of Shipping time 
                    if store.location==city and ThirdChoiceTime<ST["B3CC"]:
                         ST["Best3rdCityChoice"]=store
                         ST["B3CC"]=ThirdChoiceTime #Best 3rd Option
                    elif ThirdChoiceTime<ST["B3C"]: 
                        ST["Best3rdChoice"]=store 
                        ST["B3C"]=ThirdChoiceTime #Best Foreign 3rd option

    WithdrawAndRestock(ST,amount,city,order) #2nd part (Transaction)
```
the **WithdrawAndRestock** Function will look at the dictionary and based on the stores found will choose which one is the better one to make the transaction, it will close the deal, **restock** the structures and afterwards generate a **receipt** formatted into a table. **As stated before local Stores will always be considered before the foreing stores**.

Example Code
```python
def WithdrawAndRestock(ST: dict,amount: int,city: str,order: str): #Will analyze all the Dict Options in order of Importance, will make the transaction, restock the sec Warehouse and store and generate a receipt
    #1st Options, No need of support from the Secondary Warehouse
    if ST["BestCityStore"] is not None:       
        ST["BestCityStore"].WithdrawInventory(amount)
        ST["BestCityStore"].Restock()      
        ST["BestCityStore"].sells+=1
        Info=[(f"Store: {ST["BestCityStore"].name}","bold bright_green"),
        (f"Amount: {amount} Lego Pieces","bold blue1"),
        (f"Order Type: {order}","bold red1"),
        (f"Shipping Time: Inmediate","bold gold3"),
        (f"Local: {city}","bold purple")]

    elif ST["Best2ndChoice"] is not None:
        inventory=ST["Best2ndChoice"].inventory
        ST["Best2ndChoice"].WithdrawInventory(inventory)
        ST["Best2ndChoice"].Restock()
        remaining=amount-inventory     
        ST["Best2ndChoice"].WithdrawInventory(remaining);       
        ST["Best2ndChoice"].Restock()
        ST["Best2ndChoice"].sells+=1;
        Info=[(f"Store: {ST["Best2ndChoice"].name}","bold bright_green"),
        (f"Support: {ST["Best2ndChoice"].supplied_by.name}","bold dark_red"),
        (f"Amount: {amount} Lego Pieces","bold blue1"),
        (f"Order Type: {order}","bold red1"),
        (f"Shipping Time: {ST["B2C"]} Days","bold gold3"),
        (f"Shipping from-to: {ST["Best2ndChoice"].location} ---> {city}","bold purple")] 

    table=Table(Column(header="Receipt",justify="center"),show_lines=True)#Formatting of the receipt
    for label,color in Info: #Generation of receipt
        table.add_row(Text(label,style=color))
    print();console.print(table)      
```
These are just a few of the Examples from the actual code that show the process of transaction, the first if block contains the Best Local City to make the transaction, while the Elif block contains a store that needs the help of a secondary warehouse, as the order is too big for the store to handle it all by itself. And at the end, the process which formats the receipt is shown

**resulting in the following output**
![alt text](screenshots/ReceiptGeneration.jpg)

##### **List and Info Display type functions**

their sole job is to display the info of a determined structure or a set of structures generally formatting it into a table, implemented with the help of Python's **Rich library**. Depending on the case and where the structure is located wether it is located at surface level or not, it will look for a certain structure and show its info

![alt text](screenshots/InfoTable.jpg)

Or on the flip side if the user decided to view a list, Batman will view the following

![alt text](screenshots/ListTable.jpg)

#### Other UI examples
**Cities**

![alt text](screenshots/CityTable.jpg)

**Store Types**

![example](screenshots/StoreTypeTable.jpg)


#### Input Validation
Various Functions were implemented for this purpose. It's implementation was necessary in order to avoid crashes and errors that can occurr When performing math operations. these functions can also guide the user into providing the right datatype or response. We can categorize the functions CancelInput and CancelInputint as input validations, although other functions do it more thouroughly, these functions were implemented to let the user cancel a process when desired, that way if Batman made a mistake he can always exit the process.

#### Design Choices

- **Sets** were chosen over **lists** because they promote **Uniqueness**

- **Rich Library** was used to enhance **visualization** and make it more appealing through texts, messages and emojis

- **Classes** like Secondary warehouse and store have an atribute called **Supplied_by** which is a reference to it's supplier, this provides an easier connection between all the structures helping the programmer **access to the supplier and its methods at any given moment** making the delete and transaction processes easier and simpler

### Test_GothamCityCommerce.py
this file was implemented to test some of the Input validation functions. It contains 4 Functions testing CancelInput, CancelInputInt, NameCheck and CheckString, because two of these functions prompted user for input, I had to set atributes before hand in those specific cases. To run the tests the pytest Library was implemented 

## Installation
Clone the repository and navigate to project directory
```bash
#Cloner repository
git clone <FutureUrl>
cd GothamCityCommerce
```

## Create Virtual Environment
**Note:** Create it from cmd/Command prompt if Powershell does not let you 
```
python -m venv myenv  
myenv\Scripts\activate
```

## Dependencies
- Python 3.6 version or higher
- Rich Library 13.0.0 or higher
- Pytest library 

Versions I used:
- python 3.12.3
- Rich Library 14.1.0
- pytest 8.4.2

## Install dependencies
```
pip install -r requirements.txt
```
or if you'd like to install it yourself
```
pip install rich
pip install pytest
```
**Note:** if using vscode sometimes intellisense does not recognize the libraries even though they are installed in the virtual environment, despite of this the code will run just fine 
## Run Application
In the terminal type this
```
python GothamCityCommerce.py
```

## Run test

In the terminal try any of these alternatives
```cmd
pytest test_GothamCityCommerce.py
```
```
pytest test_GothamCityCommerce.py -v
```
```
python -m pytest test_GothamCityCommerce.py
```