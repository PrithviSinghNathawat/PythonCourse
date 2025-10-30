# import pandas

# # data = pandas.read_csv("weather_data.csv")

# # monday = data[data.day == "Monday"]
# # temp = monday.temp[0]
# # print((temp*9/5)+32)

# data_dct = {
#     "students":["Amy","James","Angela"],
#     "scores":[76,56,65]
# }
# data = pandas.DataFrame(data_dct)
# data.to_csv("new_data.csv") 

import pandas

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20250709.csv")

Gray = len(data[data["Primary Fur Color"] == "Gray"])
Cinnamon = len(data[data["Primary Fur Color"] == "Cinnamon"])
Black = len(data[data["Primary Fur Color"] == "Black"])

data_dict={
    "Color":["Gray","Cinnamon","Black"],
    "Count":[Gray,Cinnamon,Black]
}

data_set = pandas.DataFrame(data_dict)
data_set.to_csv("new_data.csv")

print(data_set )


