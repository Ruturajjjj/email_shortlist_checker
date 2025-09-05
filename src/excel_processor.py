import pandas as pd
import io
from enum import Enum

class SearchStatus(Enum):
    FOUND = 1
    NOT_FOUND = 2
    ERROR = 3

def find_in_sheet(attachment_data, user_details, search_columns):
    try:
        excel_file = io.BytesIO(attachment_data)
        df = pd.read_excel(excel_file)

        df.columns = df.columns.str.strip()

        #converting all data to string for consistent matching
        for col in df.columns:
            df[col] = df[col].astype(str)

        user_name = user_details['name']
        user_roll = str(user_details['roll_number'])

        #find the actual column names used in sheet
        name_col = next((col for col in search_columns['name_columns'] if col in df.columns), None)
        roll_col = next((col for col in search_columns['roll_no_columns'] if col in df.columns), None)

        if not name_col or not roll_col:
            print("Could not find required columns (Name/Roll No.) in the Excel file.")
            return SearchStatus.ERROR
        
        #Search for user details
        match = df[(df[name_col].str.strip() == user_name) & (df[roll_col].str.strip() == user_roll)]

        if not match.empty:
            return SearchStatus.FOUND
        else:
            return SearchStatus.NOT_FOUND
    
    except Exception as e:
        print(f"Error processing Excel file: {e}")
        return SearchStatus.ERROR