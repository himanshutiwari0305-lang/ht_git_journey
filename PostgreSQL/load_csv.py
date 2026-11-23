import os
import csv
from pathlib import Path
from dotenv import load_dotenv
import logging
from PosgreSQLdb_connection import db_cursor

load_dotenv()

file_path = Path(__file__).parent / "employee_feed.csv" #path(__file__).parent gives the directory of the current script, and / "employee_feed.csv" appends the filename to that directory path, creating a complete path to the CSV file.

log_dir = Path(
    os.getenv(
        "LOG_DIR",
        Path.home() / "etl_logs" / "employee_pipeline"
    )
)#log_dir is a path object representing the directory where log files will be stored. LOG_DIR is an environment variable mentioned in the .env file. If LOG_DIR is not set, it defaults to a directory named "etl_logs/employee_pipeline" in the user's home directory.

log_dir.mkdir(parents=True, exist_ok=True)

log_path = log_dir / "load_csv.log"
#log_path = Path(__file__).parent / "logs" / "load_csv.log" #path(__file__).parent gives the directory of the current script, and / "load_csv.log" appends the filename to that directory path, creating a complete path to the log file.
logging.basicConfig(filename=log_path, level=logging.INFO, filemode='a', format='%(asctime)s - %(levelname)s - %(message)s') # Configure the logging module to write log messages to a file specified by log_path. The log level is set to INFO, meaning that messages with a severity level of INFO and above will be logged. The filemode='a' argument specifies that log messages should be appended to the file if it already exists. The format argument defines the structure of the log messages, including the timestamp, log level, and message content.
#logging.info("This is an info message")
#logging.warning("This is a warning message")
#logging.error("This is an error message")

def data_validation(row):
    # Validate employee_name
    if not row['employee_name']:
        logging.warning(f"Employee name is empty for record with employee_code {row['employee_code']}. Inserting into staging table.")
        return False

    # Validate salary
    try:
        if row['salary'].strip() == '':
            row['salary'] = None  # Set salary to None if it's an empty string
        else:
            row['salary'] = float(row['salary'])  # Convert salary to float
    except ValueError:
        logging.error(f"Invalid salary value '{row['salary']}' for record with employee_code {row['employee_code']}.")
        return False # here, returning False indicates that the row has failed validation and should be logged.
        
    return True

def process_employee_record(cur, row):
    #fetched_count = cur.fetchone()[0]  # fetchone() retrieves the first row of the result set, and [0] accesses the first column (the count value).
    logging.info(f"Inserting record with employee_code {row['employee_code']}.")
    cur.execute("INSERT INTO stg_employee_feed (employee_code, employee_name, department, salary, city, joining_date) VALUES (%s, %s, %s, %s, %s, %s)",
                              (row['employee_code'], row['employee_name'], row['department'], row['salary'], row['city'], row['joining_date']))
    if cur.rowcount == 0:
        logging.warning(f"Record with employee_code {row['employee_code']} already exists in employee_dim. Skipping insertion.")

def adding_dim_employee(cur):
    logging.info(f"Adding record to employee_dim table.")
    cur.execute("""with staging_table as(
select employee_code,employee_name,department,salary,city,joining_date,
row_number() over (partition by employee_code order by joining_date desc) rn 
from stg_employee_feed)
MERGE INTO employee_dim as t
    USING staging_table as s
    ON (s.employee_code = t.employee_code)
    WHEN MATCHED AND s.rn = 1 THEN
    UPDATE SET employee_name =s.employee_name, department =s.department,
        salary =s.salary, city =s.city, joining_date =s.joining_date
    WHEN NOT MATCHED AND s.rn = 1 THEN
    INSERT (employee_code , employee_name , department ,salary , city , joining_date)
    VALUES (s.employee_code , s.employee_name , s.department ,s.salary , s.city , s.joining_date)""")

    if cur.rowcount == 0:
        logging.warning(f"Record with employee_code {row['employee_code']} already exists in employee_dim. Skipping insertion.")

def main():            
    with open(file_path, "r", newline='', encoding='utf-8') as file:
        #reader = csv.reader(file)
        logging.info("CSV Processing started.")
        reader = csv.DictReader(file)  # DictReader reads the CSV file and returns each row as a dictionary, where the keys are the column headers and the values are the corresponding data for that row.
        with db_cursor() as cur:
            cur.execute("TRUNCATE TABLE stg_employee_feed")  # Clear the staging table before inserting new records.
            for row in reader:
                if not data_validation(row):
                    logging.warning("Skipping invalid row for employee_code %s", row["employee_code"], 
                                extra={"row": row}
                        )  # Log a warning message indicating that the row is being skipped due to validation failure. The extra argument allows you to include additional context in the log message, such as the row data.
                    continue  # Skip the current iteration of the loop and move to the next row in the CSV file.
                else:
                    process_employee_record(cur, row)  # Pass the cursor and the current row to the process_employee_record function for processing.
                #print(row)  # row is a standard list: ['Alice', 'Engineer', 'IT']
            adding_dim_employee(cur)        

        logging.info("CSV Processing completed.")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        logging.error(f"An error occurred: {Exception}", exc_info=True)  # Log the exception with traceback information for debugging purposes.
        raise  # Re-raise the exception to propagate it further up the call stack, allowing for additional handling or termination of the program.
            


    