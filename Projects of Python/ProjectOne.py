"""<Project Sammary>"""
"""
This is the First Project by basics Python 
Project =>( To do )
The Idea of This is Project
'That Person input Tasks in your Day Before Start The Day Assigne The Tasks   
And After Finish The Task  Write Done "  And At The End of Day He Read The Tasks That < Done >And< Not Done >"
"""
#-------------------------------------------# 
print("===============<Welcome>==================")
print("=============App Task Maneger=============")
#-------------------------------------------# 
DataSetTasks=[]
def mainFunction():
   Massage=""" 1-Add Tasks in App
   2-Mark Task As Complete 
   3-View Tasks
   4-Quit """
   # print("=========================") 
   while True:
    print("==========================================")
    print(Massage)
    print("==========================================")
    Choice=input("Enter The Choice: ")
    if   Choice== "1":
        # Add Tasks To List # 
        Add_Tasks()
    elif Choice== "2":  
        # Mark That Task End #   
        Mark_Complete()
    elif Choice=="3":
        # View Tasks #
        View_Tasks()
    elif Choice=="4":
        # Quit or Exist # 
        break 
    else :
        print("Invalid Choice Enter Again Choice From 1 To 4😠")
#-------------------------------------------# 
# Section of Function
#-------------------------------------------# 
def Add_Tasks():
    AddTask=input("Enter The Task : ") 
    Taskinfo={"Task":AddTask,"Status":False}
    DataSetTasks.append(Taskinfo)
    # print(DataSetTasks) # Show All The Tasks
    print("The Task is Added 👌")
    print("The Opearation of Add Successfuly😊")
#---------------# 
def Mark_Complete():
    Notcompelet_Tasks=[task for task in DataSetTasks if task["Status"]==False]
    if len(Notcompelet_Tasks)==0:
      print("All The Tasks is Compeleted 😊")
      return 
    # print(Notcompelet_Tasks)    # Show all Task Not Completed
    for i,Name in enumerate(Notcompelet_Tasks):
        print(f"{i+1}-{Name['Task']}")
    # print("==================================")
    try:
      numberOfTask=int(input("Enter The Number of The Task That Compelet : "))
      if (numberOfTask < 1) or numberOfTask >len(Notcompelet_Tasks):
          print("Invalid Number The Number Is Out Of Range 😠")
          return 
      Notcompelet_Tasks[numberOfTask-1]["Status"]=True
      print("Task Mark Compeleted")
    except ValueError:
        print("invalid Please Enter The Number of Task 😠")
    except IndexError:
        print("invalid Number The Number Is Out Of Range 😠")      
#---------------# 
def View_Tasks():
    if len(DataSetTasks)==0:
        print("Not Task Here To View....!")
        return
    for j,name in enumerate(DataSetTasks):
        if name["Status"]:
            Compelet="✓"
        else:
            Compelet="✕"    
        print(f"{j+1}-[{name['Task']}] =>{Compelet}")  
#-------------------------------------------# 
# Call Main Function #
mainFunction()