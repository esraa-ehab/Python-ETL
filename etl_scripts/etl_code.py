import pandas as pd
import glob
import xml.etree.ElementTree as et
from datetime import datetime

log_file = "/Users/user/Documents/python-etl/etl_scripts/log_file.txt" 
target_file = "/Users/user/Documents/python-etl/etl_scripts/transformed_data.csv" 
source_dir = "data"

def extract_csv(file_path):
    df = pd.read_csv(file_path)
    return df

def extract_json(file_path):
    df = pd.read_json(file_path, lines=True)
    return df

def extract_xml(file_path):
    df = pd.DataFrame(columns=['name','height','weight'])
    tree = et.parse(file_path)
    root = tree.getroot()

    for person in root:
        name = person.find("name").text
        height = float(person.find("height").text)
        weight = float(person.find("weight").text)
        df = pd.concat([df, pd.DataFrame([{'name' : name, 'height': height, 'weight': weight}])], ignore_index=True)
    
    return df

def extract_all():
    df = pd.DataFrame(columns=['name','height','weight'])

    for csv_file in glob.glob(f"{source_dir}/*.csv"):
        if csv_file != target_file:
            df = pd.concat([df, pd.DataFrame(extract_csv(csv_file))], ignore_index=True)

    for json_file in glob.glob(f"{source_dir}/*.json"):
        df = pd.concat([df, pd.DataFrame(extract_json(json_file))], ignore_index=True)

    for xml_file in glob.glob(f"{source_dir}/*.xml"):
        df = pd.concat([df, pd.DataFrame(extract_xml(xml_file))], ignore_index=True)

    return df

def transform(data): 
    # Convert inches to meters
    data['height'] = round(data.height * 0.0254,2) 
 
    # Convert pounds to kilograms
    data['weight'] = round(data.weight * 0.45359237,2) 
    
    return data 

def load_data(data, target_file):
    data.to_csv(target_file)

def log(message):
    timestamp_format = '%Y-%h-%d-%H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open(log_file, "a") as f:
        f.write(timestamp + "," + message + "\n")