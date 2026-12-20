# Name: Rampem Pradeep
# Roll Number: RU-25-11123

import pandas as pd
rows=[
[1001,"2026-11-01","East","Food","Rice",5,50],[1002,"2026-11-02","West","Clothes","Shirt",3,400],
[1003,"2026-11-03","North","Electronics","Mouse",4,250],[1004,"2026-11-04","South","Food","Oil",2,160],
[1005,"2026-11-05","East","Clothes","Jeans",2,700],[1006,"2026-11-06","West","Food","Wheat",6,45],
[1007,"2026-11-07","North","Electronics","Keyboard",2,800],[1008,"2026-11-08","South","Clothes","T-shirt",4,300],
[1009,"2026-11-09","East","Food","Sugar",5,48],[1010,"2026-11-10","West","Electronics","Speaker",1,1200],
[1011,"2026-11-11","North","Food","Tea",3,180],[1012,"2026-11-12","South","Electronics","Cable",8,90],
[1013,"2026-11-13","East","Clothes","Jacket",1,1500],[1014,"2026-11-14","West","Food","Salt",10,20],
[1015,"2026-11-15","North","Clothes","Cap",3,150],[1016,"2026-11-16","South","Food","Flour",4,55]]
cols=["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
df=pd.DataFrame(rows,columns=cols)
df.loc[2,"Units_Sold"]=None; df.loc[5,"Unit_Price"]=None; df.loc[8,"Region"]=None
df=pd.concat([df,df.iloc[[0,1]]],ignore_index=True)
print("Original data:\\n",df)
df=df.drop_duplicates()
df["Units_Sold"]=df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"]=df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"]=df["Region"].fillna(df["Region"].mode()[0])
df["Total_Sales"]=df["Units_Sold"]*df["Unit_Price"]
print("\\nCleaned data:\\n",df)
print("\\nloc filter:\\n",df.loc[df.Total_Sales>1000,["Order_ID","Product","Total_Sales"]])
print("\\niloc first five:\\n",df.iloc[:5])
print("\\nRegion summary:\\n",df.groupby("Region").Total_Sales.agg(["sum","mean","count"]))
print("\\nCategory summary:\\n",df.groupby("Category").Total_Sales.agg(["sum","mean","count"]))
print("\\nDescribe:\\n",df.describe())
df.to_csv("cleaned_sales.csv",index=False)
