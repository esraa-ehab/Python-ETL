from elt_scripts.etl_code import *

log("ETL Job Started") 

# Extract
log("Extract phase Started") 
extracted_data = extract_all() 
log("Extract phase Ended") 

#Transform
log("Transform phase Started") 
transformed_data = transform(extracted_data) 
print("Transformed Data") 
print(transformed_data) 
log("Transform phase Ended") 

#Load
log("Load phase Started") 
load_data(transformed_data, target_file) 
log("Load phase Ended") 
 
log("ETL Job Ended") 
