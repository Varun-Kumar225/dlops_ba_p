# 1
import os
from pathlib import Path
import logging # to moniter or trace any appli. we need logs
logging.basicConfig(level=logging.INFO, format='[%(asctime)s: %(message)s:]')# now what we need to show in logs

project_name = "cnnClassifier"# now naming the project [if we want to update the name...]

# now we need to make so many files...so
list_of_files=[
    ".github/workflows/.gitkeep",# making file using githup from workflows[when we were making CI/CD then we needed aoutomation workflow so the skript for it will be written in this file]
    f"src/{project_name}/__init__.py",# here we are making project_name as pacage under src folder
    f"src/{project_name}/components/__init__.py",# here we kept file of model trainning , data ingestion etc.
    f"src/{project_name}/utils/__init__.py",# here we keep our parameters like lerning rate etc
    f"src/{project_name}/config/__init__.py",# here we keep our configurations meanig which file will be imported which will be deleted etc
    f"src/{project_name}/config/configuration.py",# this file will moniter all the parameters
    f"src/{project_name}/pipeline/configuration.py",# to run a work flow means , if we make many-diff. moduler files then we make file named pipeline then inside it, for all the created file we make classes and object of thoes classes will be inzilized here ,so when we run the pipeline file all file run automaticaly...
    f"src/{project_name}/entity/__init__.py",# 
    f"src/{project_name}/constants/__init__.py",#
    "config/config.yaml", # storing ymal file here , config.yaml: Here we write scripts Like data ingestion, what will be the data load, where it will go ,Where will be the model trained etc
    "dvc.yaml",# Or Github updates on textual data , But when we have too many numbers Then Github is not optimal for that so we need [Data version control], So data will be tracked using DVC,else every thing tracked by github
    "parmas.yaml",# To write scripting of learning rate , like batch size
    "requirments.txt",# to intall packages
    "setup.py",# If we want to push this application as an package
    "research/trails.ipynb",# For experiments here we run a Jupyter file, If everything works fine here then we update our modular coding
    "templates/index.html"# UI[front end]

] # Now to make all these upper files we need to run a loop...

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir,filename = os.path.split(filepath) # Now what we need in a file

    # If file path give value zero 
    if filedir !="": # Checking file path isn't blank
        os.makedirs(filedir,exist_ok=True) # eixst_ok = True Skip if filedir. already there
        logging.info(f"creating directory: {filedir} for the file: {filename}") # If everything is there then return this

    if(not os.path.exists(filepath)) or (os.path.getsize(filepath)==0):
        with open(filepath,"w") as f:
            pass
            logging.info(f"creating empty file: {filepath}")
    else:
        logging.info(f"{filename} is already exist")