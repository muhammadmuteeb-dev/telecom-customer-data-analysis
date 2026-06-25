import pandas as pd
import numpy as np

df = pd.read_csv("./assets/telecom_customer.csv")

print(f"Orignal Data:\n {df}")
df["Join_Date"] = pd.to_datetime(df["Join_Date"])
print(f"Basic information:\n\n {df.info()}")
print("\n\n")
df.drop_duplicates(inplace=True)
print(f"Only first five rows Data:\n\n {df.head()}")
print("\n\n")
df["Monthly_Bill"] = np.abs(df["Monthly_Bill"])
print(f"Empty Data record:\n\n {df.isnull().sum()}")
print("\n\n")
df["Monthly_Bill"].fillna(df["Monthly_Bill"].median() , inplace=True)
print(f"Filled the monthly Bill data:\n\n {df}")
print("\n\n")
df["Months_Used"].fillna(df["Months_Used"].median() , inplace=True)
print(f"Filled the monthly Bill data:\n\n {df}")
print("\n\n")
print(f"Again Empty Data record:\n\n {df.isnull().sum()}")
print("\n\n")

df["Year"] = df["Join_Date"].dt.year
df["Months"] = df["Join_Date"].dt.month_name()
df["Day"] = df["Join_Date"].dt.day_name()

print(f"Adding the column of Year,Month,Day:\n\n {df}")

City_Wise_Monthly_Bill = df.groupby("City")["Monthly_Bill"].sum().sort_values(ascending=False)
print(f"City Wise Total Monthly Bill:\n\n {City_Wise_Monthly_Bill}")
print("\n\n")


City_Wise_Monthly_Used = df.groupby("City")["Months_Used"].sum().sort_values(ascending=False)
print(f"City Wise Total Monthly Used Units:\n\n {City_Wise_Monthly_Used}")
print("\n\n")
City_Wise_Status = df.groupby("City")["Status"].value_counts()
print(f"City Wise Total Monthly Bill:\n\n {City_Wise_Status}")
print("\n\n")
City_Wise_Customers = df.groupby("City")["Customer_Name"].value_counts()
print(f"City Wise Total Monthly Customers:\n\n {City_Wise_Customers}")
print("\n\n")
City_Wise_Payment_Method = df.groupby("City")["Payment_Method"].value_counts()
print(f"City Wise Total Monthly Payment Method:\n\n {City_Wise_Payment_Method}")
print("\n\n")

print(df[["Customer_Name", "City", "Payment_Method"]])

CityWiseCustomer = df["City"].value_counts().sort_values(ascending=False)
print(f"City Wise Most Customers:\n\n {CityWiseCustomer}")

Revenew = CityWiseCustomer.idxmax()
print(f"Top City Customers {Revenew}")
print("\n\n")
TotalSum = City_Wise_Monthly_Bill.sum()
print(f"All of the cities monthly Bill: {TotalSum}")
print("\n\n")
Average = City_Wise_Monthly_Bill.mean()
print(f"All of the cities Average Bill: {Average}")
print("\n\n")


HighestCityBill = City_Wise_Monthly_Bill.idxmax()
print(f"This City Has higest Monthly Bill: {HighestCityBill}")
print("\n")
LowestCityBill = City_Wise_Monthly_Bill.idxmin()
print(f"This City Has lowest Monthly Bill: {LowestCityBill}")

# Fixed line: access the bill amount for the highest city using the series
HigestPayingCityTotalBill = City_Wise_Monthly_Bill[HighestCityBill]
print(f"{HighestCityBill} has Total Paying Bill is: {HigestPayingCityTotalBill}")

df.to_csv("MonthlyBill.csv", index=True)
df.to_excel("MonthlyBill.xlsx", index=True)
print("\n\n")
print("Csv File and Excell file up;oading Successfully")