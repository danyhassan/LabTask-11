print("TASK1")
print("welcome to CS-117 python lab")
print("programs follow precise instructions")
number_of_files = int(input("enter the number of files: "))
average_size_in_MB = float(input("enter the average size of files (in MBs) : "))
total_MB = number_of_files * average_size_in_MB
print("The size of all files in MBs is: ", total_MB)
print("The size of all files in GBs is: ", total_MB / 1024)

print("TASK2")
student_name = "Danyal"     #string   
file_countt = 20              #int    
average_size_in_MBs = 50.0     #float  
backup_required = True         #bool 
print(student_name)
print(file_countt)
print(average_size_in_MBs)
print(backup_required)

print("TASK3")
name = input("enter your name: ")
print("Welcome, ", name)
file_count = int(input("Enter number of files: "))
#int() is needed here so that the return data type of file_count is integer
average_size_mb = float(input("Enter average file size in MB: "))
total_mb = file_count * average_size_mb
print("Total storage in MB:", total_mb)

print("TASK4")
student_name = input("enter thy name: ")
files_count = int(input("enter the number of files: "))
average_size_mbs = float(input("enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
total_mbs = files_count * average_size_mbs
total_GB = total_mbs / 1024
total_megabits = total_mbs * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
print("Student:", student_name)
print("Total storage (MBs):", total_mbs)
print("Approximate total storage (GBs):", total_GB)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)

print("TASK5")
print("FIXING errors in given code")
#name = input("Enter your name: "
#print("Hello", name)
name = input("\nenter your name: ") #syntax error: end brace was missing
print("Welcome, ", name)
#age = input("Enter your age: ")
#next_age = age + 1
#print(next_age)
age = int(input("\nenter your age: "))  #runtime error: the return value had data type string, it needed to be integer to be performed and arithmetic op on
next_age = age + 1
print("Next age: ", next_age)
#total_mb = 2048
#total_gb = total_mb * 1024
#print(total_gb)
total_Mbs = 2048
total_Gb = total_Mbs / 1024 #logical error: * needed to be replaced by / for proper conversion
print("\nTotal storage in MB:", total_Mbs)






