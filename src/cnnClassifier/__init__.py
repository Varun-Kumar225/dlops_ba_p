# 3
# There should be a folder to store all our logs
import os
import sys
import logging

logging_str = "[%(asctime)s: %(levelname)s: %(module)s: %(message)s]" # format of logging

# folder where all our logs are going to store
log_dir = "logs"
log_filepath = os.path.join(log_dir,"running_logs.log") # Meaning under the logs folder all the logs will be inside of running_logs.log 
os.makedirs(log_dir,exist_ok=True) # eixst_ok = True    run if log_dir already there

# formating of logs
logging.basicConfig(
    level= logging.INFO,
    format = logging_str,
    handlers=[
        logging.FileHandler(log_filepath),# giving file path 
        logging.StreamHandler(sys.stdout) # to return it's o/p
    ]
)

logger = logging.getLogger("cnnClassifierLogger")

