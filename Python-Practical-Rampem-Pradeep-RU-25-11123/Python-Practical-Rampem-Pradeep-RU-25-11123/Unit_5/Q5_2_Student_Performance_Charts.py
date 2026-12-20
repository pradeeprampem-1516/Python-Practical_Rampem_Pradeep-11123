# Name: Rampem Pradeep
# Roll Number: RU-25-11123

import pandas as pd
import matplotlib.pyplot as plt
students=[]
for i in range(1,26):
    students.append({"Student":f"Student {i}","Python":(55+i*3)%101,"Maths":(48+i*4)%101,
    "English":(60+i*2)%101,"DSA":(50+i*3)%101,"AI":(45+i*4)%101})
df=pd.DataFrame(students); subjects=["Python","Maths","English","DSA","AI"]
df["Total"]=df[subjects].sum(axis=1); df["Percentage"]=df.Total/500*100
def grade(p):
    if p>=80:return "A"
    if p>=70:return "B"
    if p>=60:return "C"
    if p>=50:return "D"
    return "F"
df["Grade"]=df.Percentage.apply(grade)
print(df.to_string(index=False)); print("\\nSubject averages:\\n",df[subjects].mean())
avg=df[subjects].mean()
plt.figure(figsize=(9,5)); bars=plt.bar(subjects,avg,label="Average marks")
plt.title("Average Marks by Subject"); plt.xlabel("Subjects"); plt.ylabel("Average Marks")
plt.grid(axis="y",alpha=.3); plt.legend()
for bar in bars: plt.text(bar.get_x()+bar.get_width()/2,bar.get_height()+.5,f"{bar.get_height():.1f}",ha="center")
plt.tight_layout(); plt.savefig("subject_average_bar.png",dpi=300); plt.close()
counts=df.Grade.value_counts()
plt.figure(figsize=(7,5)); explode=[.1 if v==counts.max() else 0 for v in counts.values]
plt.pie(counts.values,labels=counts.index,autopct="%1.1f%%",explode=explode,startangle=90)
plt.title("Grade Distribution"); plt.legend(title="Grades"); plt.tight_layout()
plt.savefig("grade_distribution_pie.png",dpi=300); plt.close()
plt.figure(figsize=(8,5)); plt.hist(df.Percentage,bins=8,edgecolor="black",label="Students")
plt.title("Distribution of Student Percentages"); plt.xlabel("Percentage"); plt.ylabel("Number of Students")
plt.grid(axis="y",alpha=.3); plt.legend(); plt.tight_layout()
plt.savefig("percentage_histogram.png",dpi=300); plt.close()
df.to_csv("student_performance.csv",index=False)
print("Saved three PNG charts and student_performance.csv")
