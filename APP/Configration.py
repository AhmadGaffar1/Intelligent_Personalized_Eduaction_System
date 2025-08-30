####################################################################################################
# Configration

from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Global constants
NumberOfSubject: int = 10
Min_Grade: float = 00.0
Max_Grade: float = 100.0
Pass_Grade: float = 00.0

# All Student ID in a list
IDs = [
    # Student_ID
    # Student_ID
]

# Memory for saving each student history by his ID
chat_history = {
    # Student_ID: Student Chat History
    # Student_ID: Student Chat History
}

# Load .env variables
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize FastAPI APP
APP = FastAPI(title="Edulga  ( Intelligent Personalized Education System API )")

####################################################################################################