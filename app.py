from flask import Flask, render_template, request

app = Flask(__name__)

def num_of_hosts(hosts):

    subnet_mask = None

    for i in range(31, 0, -1):
        if (2**(32-i)) - 2 >= hosts:
            subnet_mask = i
            break  

    if subnet_mask is None:
        return "Cannot calculate subnet"

    
    if subnet_mask <= 8:
        return f"{256-(2**(8-subnet_mask))}.0.0.0"
    elif 8 < subnet_mask <= 16:
        return f"255.{256-(2**(16-subnet_mask))}.0.0"
    elif 16 < subnet_mask <= 24:
        return f"255.255.{256-(2**(24-subnet_mask))}.0"
    else:
        return f"255.255.255.{256-(2**(32-subnet_mask))}"

        

def subnetting(host_ip):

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

    return [network, broadcast, subnet_mask, host_range]
        


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/hosts", methods=["GET", "POST"])
def hosts():
    subnet_mask = None

    if request.method == "POST":
        hosts = int(request.form["hosts"])
        subnet_mask = num_of_hosts(hosts)

    return render_template("hosts.html", subnet_mask=subnet_mask)

@app.route("/networks", methods=["GET", "POST"])
def networks():
    result = None

    if request.method == "POST":
        ip = request.form["ip"]
        result = subnetting(ip)

    return render_template("networks.html", result=result)



if __name__ == "__main__":
    app.run(debug=True)