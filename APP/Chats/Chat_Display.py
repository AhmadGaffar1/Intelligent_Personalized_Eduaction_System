####################################################################################################
# Display each student chat in a separated files
# Each student have a separated file for display his chat history with Edulga Agent

import os
from uuid import UUID
from APP.Fake_Database import students



def Chat_Display_in_Markdown_file(id: UUID, index: int,Student_Request: str, Agent_Response):

    # Project Directory
    # Project_Directory = os.path.dirname(os.path.abspath(__file__))

    # declare unique markdown file name for each student, then saved into object "file_name"
    file_name = f"{students[index].name}_Chat_{id}.md"

    # join project directory with file name, then saved into object "file_path"
    file_path = os.path.join(os.getcwd(), "APP", "Chats", file_name)

    # If file does not exist, create with header
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(f"# Chat Log for {students[index].name}\n")
            file.write(f"**Student ID:** {id}\n")
            file.write("\n====================================================================================================\n\n")

    # Append the new exchange
    with open(file_path, "a", encoding="utf-8") as file:
        # separator between turns

        file.write(f"**Student:**\n{Student_Request}\n\n")
        file.write(f"**Agent:**\n{Agent_Response}\n")

        file.write("\n\n====================================================================================================\n")

####################################################################################################