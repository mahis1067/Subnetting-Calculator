def find_subnetmask(rangee,cidr):
  power = 7
  summ = 0
  for i in range(cidr-rangee):
    summ+=2**power
    power-=1
  return summ

def find_ranges(rangee,cidr):
  power = 2**(rangee-cidr)
  num = -1
  ranges = []

  while num < 256:
    sub_range = [num+1,num+power]
    ranges.append(sub_range)
    num+=power

  return ranges


host_ip = input("Enter ip adress with CIDR (if CIDR is single digit add 0#): ")

string = ""
ip_list = []

for i in host_ip:
  if i.isdigit():
    string+=i
  else:
    ip_list.append(int(string))
    string = ""


cidr = int(host_ip[-2:])

if cidr <= 8:

  subnet_mask = find_subnetmask(0,cidr)

  for i in find_ranges(8,cidr):
    if i[0] <= ip_list[0] <= i[1]:
      network = str(i[0]) + ".0.0.0"
      broadcast = str(i[1]) + ".255.255.255"
      subnet_mask = str(subnet_mask) + ".0.0.0"
      host_range = str(i[0]) + ".0.0.1 - " + str(i[1]) + ".255.255.254"
      break

elif 8 < cidr <= 16:

  subnet_mask = find_subnetmask(8,cidr)

  for i in find_ranges(16,cidr):
    if i[0] <= ip_list[1] <= i[1]:
      network = str(ip_list[0])+ "."+ str(i[0]) + ".0.0"
      broadcast = str(ip_list[0])+ "."+ str(i[1]) + ".255.255"
      subnet_mask = "255."+ str(subnet_mask) + ".0.0"
      host_range = str(ip_list[0])+ "."+ str(i[0]) + ".0.1 - " + str(ip_list[0])+ "."+ str(i[1]) + ".255.254"
      break

elif 16 < cidr <= 24:
  subnet_mask = find_subnetmask(16,cidr)

  for i in find_ranges(24,cidr):
    if i[0] <= ip_list[2] <= i[1]:
      network = str(ip_list[0])+ "."+ str(ip_list[1])+ "." + str(i[0]) + ".0"
      broadcast = str(ip_list[0])+ "."+ str(ip_list[1])+ "."+ str(i[1]) + ".255"
      subnet_mask = "255.255."+ str(subnet_mask) + ".0"
      host_range = str(ip_list[0])+ "."+ str(ip_list[1])+ "." +  str(i[0]) + ".1 - " + str(ip_list[0])+ "."+ str(ip_list[1])+ "." + str(i[1]) + ".254"
      break

elif cidr <= 32:
  subnet_mask = find_subnetmask(24,cidr)

  for i in find_ranges(32,cidr):
    if i[0] <= ip_list[3] <= i[1]:
      network = str(ip_list[0]) + "." + str(ip_list[1]) + "." + str(ip_list[2]) + "." + str(i[0])
      broadcast = str(ip_list[0]) + "."+ str(ip_list[1]) + "."+ str(ip_list[2]) + "." + str(i[1]) 
      subnet_mask = "255.255.255." + str(subnet_mask) 
      host_range = str(ip_list[0]) + "."+ str(ip_list[1]) + "." + str(ip_list[2]) + "." + str(i[0]+1) + " - " + str(ip_list[0]) + "." + str(ip_list[1]) + "." + str(ip_list[1])+ "." +  str(i[1]-1)
      break

print("Network:",network)
print("Broadcast:",broadcast)
print("Subnet Mask:",subnet_mask)
print("Host Range:",host_range)