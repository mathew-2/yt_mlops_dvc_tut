import os 
import pandas as pd

data1 = {
    "name" : ["Alice","Bob","Charlie"],
    "age" : [25,30,35],
    "place" : ["Chicago","Los Angeles" , "New York"]
}

df = pd.DataFrame(data1)

new_row_loc = {"name" : "GF1" ,"age":20,"place":"City1"}
df.loc[len(df.index)] = new_row_loc

new_row_loc2 = {"name" : "GF2" ,"age":30,"place":"City2"}
df.loc[len(df.index)] = new_row_loc2

data_dir = "data"
os.makedirs(data_dir,exist_ok=True)

file_path = os.path.join(data_dir,"sample_data.csv")
df.to_csv(file_path,index=False)

print(f"files has been save to {file_path}")

