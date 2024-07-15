# import bz2
# import pandas as pd
# import os

# def bz2_to_csv(bz2_file_path, csv_file_path):
#     # Check if the bz2 file exists
#     if not os.path.isfile(bz2_file_path):
#         print(f"File not found: {bz2_file_path}")
#         return

#     # Open the bz2 file and read its content
#     with bz2.open(bz2_file_path, 'rb') as bz2_file:
#         # Deserialize the data into a DataFrame
#         df = pd.read_pickle(bz2_file)
    
#     # Save the DataFrame to a CSV file
#     df.to_csv(csv_file_path, index=False)
#     print(f'CSV file created: {csv_file_path}')

# #######Path1####################


# bz2_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\EXCHANGE_AGENT.bz2'
# csv_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\EXCHANGE_AGENT.csv'


# # Print paths for debugging
# print(f"bz2 file path: {bz2_file_path}")
# print(f"csv file path: {csv_file_path}")

# # Convert the bz2 file to csv
# bz2_to_csv(bz2_file_path, csv_file_path)

# #############path2#################
# bz2_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\fundamental_ABM.bz2'
# csv_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\fundamental_ABM.csv'


# # Print paths for debugging
# print(f"bz2 file path: {bz2_file_path}")
# print(f"csv file path: {csv_file_path}")

# # Convert the bz2 file to csv
# bz2_to_csv(bz2_file_path, csv_file_path)


# ##########path3###################
# bz2_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\ORDERBOOK_ABM_FULL.bz2'
# csv_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\ORDERBOOK_ABM_FULL.csv'


# # Print paths for debugging
# print(f"bz2 file path: {bz2_file_path}")
# print(f"csv file path: {csv_file_path}")

# # Convert the bz2 file to csv
# bz2_to_csv(bz2_file_path, csv_file_path)


# ###########path4#######################
# bz2_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\POV_EXECUTION_AGENT.bz2'
# csv_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\POV_EXECUTION_AGENT.csv'


# # Print paths for debugging
# print(f"bz2 file path: {bz2_file_path}")
# print(f"csv file path: {csv_file_path}")

# # Convert the bz2 file to csv
# bz2_to_csv(bz2_file_path, csv_file_path)

# #########path5###################
# bz2_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\summary_log.bz2'
# csv_file_path = r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\summary_log.csv'


# # Print paths for debugging
# print(f"bz2 file path: {bz2_file_path}")
# print(f"csv file path: {csv_file_path}")

# # Convert the bz2 file to csv
# bz2_to_csv(bz2_file_path, csv_file_path)
# ###################################


import bz2
import pandas as pd
import os

def bz2_to_csv(bz2_file_path, csv_file_path):
    # Check if the bz2 file exists
    if not os.path.isfile(bz2_file_path):
        print(f"File not found: {bz2_file_path}")
        return

    # Open the bz2 file and read its content
    with bz2.open(bz2_file_path, 'rb') as bz2_file:
        # Deserialize the data into a DataFrame
        df = pd.read_pickle(bz2_file)
    
    # Save the DataFrame to a CSV file
    df.to_csv(csv_file_path, index=False)
    print(f'CSV file created: {csv_file_path}')

# List of file paths
file_paths = [
    (r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\EXCHANGE_AGENT.bz2', r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\EXCHANGE_AGENT.csv'),
    (r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\fundamental_ABM.bz2', r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\fundamental_ABM.csv'),
    (r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\ORDERBOOK_ABM_FULL.bz2', r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\ORDERBOOK_ABM_FULL.csv'),
    (r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\POV_EXECUTION_AGENT.bz2', r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\POV_EXECUTION_AGENT.csv'),
    (r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\summary_log.bz2', r'C:\Users\user\Abides\abides\log\rmsc03_two_hour\summary_log.csv')
]

# Iterate over the list of file paths and process each pair
for bz2_file_path, csv_file_path in file_paths:
    # Print paths for debugging
    print(f"bz2 file path: {bz2_file_path}")
    print(f"csv file path: {csv_file_path}")

    # Convert the bz2 file to csv
    bz2_to_csv(bz2_file_path, csv_file_path)
