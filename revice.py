#RegEx #File I/O

import re

from collections import Counter
with open ('dhruv.log','r') as f:
    data=f.read()

ips=re.findall(r"FAILED IP : (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})",data)

count_ip=Counter(ips)
g=open ('final_ips.txt','w')

for ip,count in count_ip.items():
    g.write(f"{ip}\n")

g.close()

# APIs + JSON

import requests

def ipx(ip):
    resourse=requests.get(f"http://ip-api.com/json/{ip}")
    data=resourse.json()

    if data['status']=='fail':
        print("INVALID")
        return
    print(f"IP : {data['query']}")
    print(f"Country : {data['country']}")
    print(f"City : {data['city']}")
    print(f"ISP : {data['isp']}")

    isp=data['isp'].lower()
    org=data['org'].lower()
    combined=isp+" "+org
   

    suspicious_words=['linode','digitelocean','aws','vultr','hosting','datacenter','server','cloud','akamai','ovh','hetzer']

    if any(word in combined for word in suspicious_words):
        print(f"SUSPICIOUS IP : {ip}")
    print(f"NORMAL IP : {ip}")

f=open('final_ips.txt','r')
data=f.read()

ip_list=data.strip().split('\n') #Explenation below


for ip in ip_list:
    ipx(ip)

'''
.strip() --> remove edges
in our program --
data=8.8.8.8
45.67.89.123
1.2.3.4
that means : 8.8.8.8\n45.67.89.123\n1.2.3.4\n {because of line .15}
So for remove last \n we use .split() 
and it's important to do , because if we direct split it then look like this :
ip='8.8.8.8' 
ip='45.33.32.156'
ip='1.2.3.4'
ip=" " <-- EMPTY! API Crash

that's why it's important to do .strip() first 

Then .split('\n') part it with \n and make list .
--8.8.8.8|part|45.67.89.123|part|1.2.3.4 then list --> [8.8.8.8,45.67.89.123,1.2.3.4]
'''


    
    
       
   

