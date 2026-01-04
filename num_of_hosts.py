hosts = int(input("Enter number of hosts: "))

for i in range(31,0,-1):
  if (2**(32-i)) - 2 >= hosts:
    subnet_mask = i
    break

if subnet_mask <= 8:
  
  final_subnet_mask = str(256-(2**(8-subnet_mask))) + ".0.0.0"
      
elif 8 < subnet_mask <= 16:

  final_subnet_mask = "255."+ str(256-(2**(16-subnet_mask))) + ".0.0"
  

elif 16 < subnet_mask <= 24:

  final_subnet_mask = "255.255."+ str(256-(2**(24-subnet_mask))) + ".0"
      

elif subnet_mask <= 32:

  final_subnet_mask = "255.255.255." + str(256-(2**(32-subnet_mask))) 
     
