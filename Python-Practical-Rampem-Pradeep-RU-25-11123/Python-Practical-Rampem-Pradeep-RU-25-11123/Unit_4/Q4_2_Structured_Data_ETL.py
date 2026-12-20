# Name: Rampem Pradeep
# Roll Number: RU-25-11123

import csv,json,xml.etree.ElementTree as ET
from statistics import mean
rows=[["ID","Name","Branch","Score","Status"],
[1,"Asha","CSE",88,"Pass"],[2,"Ravi","ECE",72,"Pass"],[3,"Neha","CSE",91,"Pass"],
[4,"Aman","ME",55,"Fail"],[5,"Priya","ECE",80,"Pass"],[6,"Kunal","CSE",67,"Pass"],
[7,"Riya","ME",76,"Pass"],[8,"Mohan","ECE",49,"Fail"],[9,"Isha","CSE",95,"Pass"],
[10,"Dev","ME",62,"Pass"]]
with open("students.csv","w",newline="") as f: csv.writer(f).writerows(rows)
with open("students.csv",newline="") as f: data=list(csv.DictReader(f))
scores=[int(r["Score"]) for r in data]
print("Count:",len(data),"Mean:",round(mean(scores),2),"Min:",min(scores),"Max:",max(scores))
groups={}
for r in data: groups.setdefault(r["Branch"],[]).append(int(r["Score"]))
for branch,values in groups.items(): print(branch,"count",len(values),"mean",round(mean(values),2))
filtered=[r for r in data if int(r["Score"])>=60]
with open("students.json","w") as f: json.dump(filtered,f,indent=4)
root=ET.Element("Students")
for r in filtered:
    student=ET.SubElement(root,"Student")
    for k,v in r.items(): ET.SubElement(student,k).text=v
ET.indent(root); ET.ElementTree(root).write("students.xml",encoding="utf-8",xml_declaration=True)
html = "<html><head><title>Student Report</title><style>body{font-family:Arial}table{border-collapse:collapse}td,th{border:1px solid gray;padding:8px}th{background:#24476b;color:white}</style></head><body><h2>Student Report</h2><table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"
for r in filtered: html += "<tr>"+"".join("<td>"+r[k]+"</td>" for k in ["ID","Name","Branch","Score","Status"])+"</tr>"
html += "</table></body></html>"
with open("students.html","w") as f: f.write(html)
print("Created students.json, students.xml and students.html")
