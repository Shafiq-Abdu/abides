# import os
# import pandas as pd
# import sys

# # Auto-detect terminal width.
# pd.options.display.width = None
# pd.options.display.max_rows = 500000
# pd.options.display.max_colwidth = 200

# if len(sys.argv) < 2:
#   print ("Usage: python read_agent_logs.py <log directory>")
#   sys.exit()


# # read_agent_logs.py takes a log directory, reads all agent log files, and produces a summary of
# # desired totals or statistics by strategy (type + parameter settings).


# # If more than one directory is given, the program aggregates across all of them.

# log_dirs = sys.argv[1:]
# stats = []

# dir_count = 0
# file_count = 0

# for log_dir in log_dirs:
#   if dir_count % 100 == 0: print ("Completed {} directories".format(dir_count))
#   dir_count += 1
#   for file in os.listdir(log_dir):
#     try:
#       df = pd.read_pickle(os.path.join(log_dir,file), compression='bz2')
#       # print(df)
#       events = [ 'AGENT_TYPE', 'STARTING_CASH', 'ENDING_CASH', 'FINAL_CASH_POSITION', 'MARKED_TO_MARKET' ]
#       event = "|".join(events)
#       df = df[df['EventType'].str.contains(event)]

#       at = df.loc[df['EventType'] == 'AGENT_TYPE', 'Event'][0]
#       if 'Exchange' in at:
#         # There may be different fields to look at later on.
#         continue

#       file_count += 1

#       sc = df.loc[df['EventType'] == 'STARTING_CASH', 'Event'][0]
#       ec = df.loc[df['EventType'] == 'ENDING_CASH', 'Event'][0]
#       fcp = df.loc[df['EventType'] == 'FINAL_CASH_POSITION', 'Event'][0]
#       fv = df.loc[df['EventType'] == 'MARKED_TO_MARKET', 'Event'][0]

#       ret = fcp - sc
#       surp = fv - sc
#       stats.append({ 'AgentType' : at, 'Return' : ret, 'Surplus' : surp })
#     except (IndexError, KeyError):
#       continue

# df_stats = pd.DataFrame(stats)

# print (df_stats.groupby('AgentType').mean())

# print ("\nRead {} files in {} log directories.".format(file_count, dir_count))
# import os
# import pandas as pd
# import sys
# import glob

# # Auto-detect terminal width.
# pd.options.display.width = None
# pd.options.display.max_rows = 500000
# pd.options.display.max_colwidth = 200

# if len(sys.argv) < 2:
#     print("Usage: python read_agent_logs.py <log directory>")
#     sys.exit()

# read_agent_logs.py takes a log directory, reads all agent log files, and produces a summary of
# desired totals or statistics by strategy (type + parameter settings).

# If more than one directory is given, the program aggregates across all of them.

# log_dirs = sys.argv[1:]
# stats = []

# dir_count = 0
# file_count = 0

# for log_dir in log_dirs:
#     if dir_count % 100 == 0: 
#         print("Completed {} directories".format(dir_count))
#     dir_count += 1

#     # Use glob to find all files matching the pattern
#     log_files = glob.glob(os.path.join(log_dir, '*'))
#     for file in log_files:
#         try:
#             df = pd.read_pickle(file, compression='bz2')
#             # print(df)
#             events = ['AGENT_TYPE', 'STARTING_CASH', 'ENDING_CASH', 'FINAL_CASH_POSITION', 'MARKED_TO_MARKET']
#             event = "|".join(events)
#             df = df[df['EventType'].str.contains(event)]

#             at = df.loc[df['EventType'] == 'AGENT_TYPE', 'Event'][0]
#             if 'Exchange' in at:
#                 # There may be different fields to look at later on.
#                 continue

#             file_count += 1

#             sc = df.loc[df['EventType'] == 'STARTING_CASH', 'Event'][0]
#             ec = df.loc[df['EventType'] == 'ENDING_CASH', 'Event'][0]
#             fcp = df.loc[df['EventType'] == 'FINAL_CASH_POSITION', 'Event'][0]
#             fv = df.loc[df['EventType'] == 'MARKED_TO_MARKET', 'Event'][0]

#             ret = fcp - sc
#             surp = fv - sc
#             stats.append({'AgentType': at, 'Return': ret, 'Surplus': surp})
#         except (IndexError, KeyError):
#             continue

# df_stats = pd.DataFrame(stats)

# print(df_stats.groupby('AgentType').mean())

# print("\nRead {} files in {} log directories.".format(file_count, dir_count))
# import pandas as pd
# import os
# import sys
# import logging

# logging.basicConfig(level=logging.DEBUG)

# def read_logs(directory):
#     # Add print statement to check directory being processed
#     logging.info(f"Processing directory: {directory}")
#     log_files = [f for f in os.listdir(directory) if f.endswith('.pkl')]
#     if not log_files:
#         logging.warning(f"No log files found in directory: {directory}")
#         return None

#     results = []
#     for log_file in log_files:
#         file_path = os.path.join(directory, log_file)
#         logging.debug(f"Reading log file: {file_path}")
        
#         try:
#             df = pd.read_pickle(file_path)
#         except Exception as e:
#             logging.error(f"Error reading file {file_path}: {e}")
#             continue
        
#         # Debugging: print the first few rows of the dataframe
#         logging.debug(df.head())
        
#         # Extract event values
#         event_types = {
#             'AGENT_TYPE': 'AgentType',
#             'STARTING_CASH': 'StartingCash',
#             'ENDING_CASH': 'EndingCash',
#             'FINAL_CASH_POSITION': 'FinalCashPosition',
#             'MARKED_TO_MARKET': 'MarkedToMarket'
#         }
        
#         result = {}
#         for event, key in event_types.items():
#             try:
#                 result[key] = df.loc[df['EventType'] == event, 'Event'].iloc[0]
#             except IndexError:
#                 logging.warning(f"Event type '{event}' not found in file {file_path}")
#                 result[key] = None
        
#         results.append(result)
    
#     return results

# if __name__ == "__main__":
#     directories = sys.argv[1:]
#     if not directories:
#         print("Please provide directories to process.")
#         sys.exit(1)
    
#     total_results = []

#     for directory in directories:
#         results = read_logs(directory)
#         if results:
#             total_results.extend(results)
    
#     if total_results:
#         df_results = pd.DataFrame(total_results)
#         summary = df_results.groupby('AgentType').agg({
#             'StartingCash': 'mean',
#             'EndingCash': 'mean',
#             'FinalCashPosition': 'mean',
#             'MarkedToMarket': 'mean'
#         })
#         print(summary)
#     else:
#         print("No results to summarize.")
    
#     print(f"Completed {len(directories)} directories")
# import pandas as pd
# import os
# import sys
# import logging

# logging.basicConfig(level=logging.DEBUG)

# def read_logs(directory):
#     # Add print statement to check directory being processed
#     logging.info(f"Processing directory: {directory}")
#     log_files = [f for f in os.listdir(directory) if is_log_file(f)]
#     if not log_files:
#         logging.warning(f"No log files found in directory: {directory}")
#         return None

#     results = []
#     for log_file in log_files:
#         file_path = os.path.join(directory, log_file)
#         logging.debug(f"Reading log file: {file_path}")
        
#         try:
#             # Adjust file reading based on actual file type (e.g., CSV, JSON, etc.)
#             if log_file.endswith('.csv'):
#                 df = pd.read_csv(file_path)
#             elif log_file.endswith('.json'):
#                 df = pd.read_json(file_path)
#             else:
#                 # Handle other file types or formats as needed
#                 logging.warning(f"Unsupported file type: {log_file}")
#                 continue
            
#             # Debugging: print the first few rows of the dataframe
#             logging.debug(df.head())
            
#             # Extract event values (adjust as per your file structure)
#             # Example assumes CSV or JSON with columns like 'EventType' and 'Event'
#             at = df.loc[df['EventType'] == 'AGENT_TYPE', 'Event'].iloc[0]
#             sc = df.loc[df['EventType'] == 'STARTING_CASH', 'Event'].iloc[0]
#             ec = df.loc[df['EventType'] == 'ENDING_CASH', 'Event'].iloc[0]
#             fcp = df.loc[df['EventType'] == 'FINAL_CASH_POSITION', 'Event'].iloc[0]
#             fv = df.loc[df['EventType'] == 'MARKED_TO_MARKET', 'Event'].iloc[0]
            
#             result = {
#                 'AgentType': at,
#                 'StartingCash': sc,
#                 'EndingCash': ec,
#                 'FinalCashPosition': fcp,
#                 'MarkedToMarket': fv
#             }
#             results.append(result)
        
#         except Exception as e:
#             logging.error(f"Error reading file {file_path}: {e}")
    
#     return results

# def is_log_file(file_name):
#     # Define your criteria for identifying log files
#     # Example: check if file starts with 'log_' and ends with '.csv'
#     return file_name.startswith('log_') and (file_name.endswith('.csv') or file_name.endswith('.json'))

# if __name__ == "__main__":
#     directories = sys.argv[1:]
#     if not directories:
#         print("Please provide directories to process.")
#         sys.exit(1)
    
#     total_results = []

#     for directory in directories:
#         results = read_logs(directory)
#         if results:
#             total_results.extend(results)
    
#     if total_results:
#         df_results = pd.DataFrame(total_results)
#         summary = df_results.groupby('AgentType').agg({
#             'StartingCash': 'mean',
#             'EndingCash': 'mean',
#             'FinalCashPosition': 'mean',
#             'MarkedToMarket': 'mean'
#         })
#         print(summary)
#     else:
#         print("No results to summarize.")
    
#     print(f"Completed {len(directories)} directories")
import pandas as pd
import os
import sys
import bz2
import logging

logging.basicConfig(level=logging.DEBUG)

def read_logs(directory):
    # Add print statement to check directory being processed
    logging.info(f"Processing directory: {directory}")
    log_files = [f for f in os.listdir(directory) if f.endswith('.bz2')]
    if not log_files:
        logging.warning(f"No log files found in directory: {directory}")
        return None

    results = []
    for log_file in log_files:
        file_path = os.path.join(directory, log_file)
        logging.debug(f"Reading log file: {file_path}")

        try:
            with bz2.open(file_path, 'rb') as f:
                df = pd.read_pickle(f)
            
            # Debugging: print the first few rows of the dataframe
            logging.debug(df.head())

            # Extract event values (adjust as per your file structure)
            # Example assumes the structure of your .bz2 files
            at = df.loc[df['EventType'] == 'AGENT_TYPE', 'Event'].iloc[0]
            sc = df.loc[df['EventType'] == 'STARTING_CASH', 'Event'].iloc[0]
            ec = df.loc[df['EventType'] == 'ENDING_CASH', 'Event'].iloc[0]
            fcp = df.loc[df['EventType'] == 'FINAL_CASH_POSITION', 'Event'].iloc[0]
            fv = df.loc[df['EventType'] == 'MARKED_TO_MARKET', 'Event'].iloc[0]

            result = {
                'AgentType': at,
                'StartingCash': sc,
                'EndingCash': ec,
                'FinalCashPosition': fcp,
                'MarkedToMarket': fv
            }
            results.append(result)

        except Exception as e:
            logging.error(f"Error reading file {file_path}: {e}")

    return results

if __name__ == "__main__":
    directories = sys.argv[1:]
    if not directories:
        print("Please provide directories to process.")
        sys.exit(1)

    total_results = []

    for directory in directories:
        results = read_logs(directory)
        if results:
            total_results.extend(results)

    if total_results:
        df_results = pd.DataFrame(total_results)
        summary = df_results.groupby('AgentType').agg({
            'StartingCash': 'mean',
            'EndingCash': 'mean',
            'FinalCashPosition': 'mean',
            'MarkedToMarket': 'mean'
        })
        print(summary)
    else:
        print("No results to summarize.")

    print(f"Completed {len(directories)} directories")

