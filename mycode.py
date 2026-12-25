import os 
import pandas as pd

data1 = {
    "name" : ["Alice","Bob","Charlie"],
    "age" : [25,30,35],
    "place" : ["Chicago","Los Angeles" , "New York"]
}

df = pd.DataFrame(data1)

data_dir = "data"

os.makedirs(data_dir,exist_ok=True)

file_path = os.path.join(data_dir,"sample_data.csv")

df.to_csv(file_path,index=False)

print(f"files has been save to {file_path}")

