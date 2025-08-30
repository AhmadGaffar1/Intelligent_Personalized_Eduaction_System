####################################################################################################
# main function that's the root of the system

from APP.Configration import APP
from APP.Routes import Student_Routes, Agent_Routes

@APP.get("/")
def root():
    return {"Message": "Hello Everyone"}

# Register routers
APP.include_router(Student_Routes.router)
APP.include_router(Agent_Routes.router)

# Run with: uvicorn main:APP --reload
####################################################################################################