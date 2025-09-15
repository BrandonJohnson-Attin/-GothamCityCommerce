# <Center>🦇 Gotham City Commerce 🦇 </Center>
## Description
A DC Comics-Batman themed **Supply chain and inventory management System**. That adapts the workflow of **real life Stores and Supermarkets to the DC Comics Universe**. The system manages a Supply chain (that could be located in multiples cities of the DC Universe) of Principal Warehouses, Secondary warehouses and Stores to allow the user (Batman) to register and create the structures listed above, aswell to delete them and buy Lego pieces from a determined store. It Has interactive menus and an improved text display, that helps Batman with the visualization of each step needed in order to perform the tasks desired. 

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

### **Functionality**
Right after the classes all the functions are listed in order of importance. First the Main menus can be found and later all the main features earlier discussed will be there. Design wise The approach taken was to implement a Createstructure function that returns a structure object with the general atributes that the children instances would need, so that later that Function can be called in order to create the Warehouses, Secondary warehouses and Stores and customize them with the aditional and unique atributes of each of the classes in their specialized function.

Example (This Code Was trimmed to only show the idea that has been tried to explain)

``` python
def CreateWarehouse(Warehouses: set) -> warehouse:  
  
  structure=Createstructure("Warehouse",Warehouses)
  if not structure: return #means the user decided to cancel the operation which made "Create structure"    	return none and exit

  while True:
       owner=CancelInput("\nEnter the Owner of the Warehouse: ")
       if owner=="cancel": console.print("\nReturning to Main Bat-Menu :running:",style="bold blue");return      		elif not CheckString(owner): continue
       else: owner=owner.title(); break 

  Warehouses.add(warehouse(structure.name,structure.location,structure.capacity,structure.inventory,owner)) 	#Adding new warehouse to the Set
```

