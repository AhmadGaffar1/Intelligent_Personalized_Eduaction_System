####################################################################################################
# only the main agent function ( communicate_with_agent )

import time
from uuid import UUID
from fastapi import Body
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from APP.Prompts import SYSTEM_PROMPT
from APP.Services.Student_Service import students
from APP.Configration import *
from APP.Chats.Chat_Display import Chat_Display_in_Markdown_file


OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4o", api_key=OPENAI_API_KEY, temperature=0)



def communicate_with_agent(id: UUID, Student_Request: str = Body (...)):
    start_time = time.time()

    # Declare only one global counter for next two loops
    I: int = 0

    # if it's the first time to chat with agent, should be set the chat rules before chatting
    # chatting rules:
        # 1- System Prompt.
        # 2- Student Profile
    if id not in chat_history.keys():
        # 1- Adding System Prompt, as a first element in the list representing student history - chat_history [0] = SYSTEM_Prompt
        chat_history[id] = [SystemMessage(content=SYSTEM_PROMPT)]
        # 2- Adding Student Profile, as a second element in the list representing student history - chat_history [1] = Student.Profile
        for i in range(I,len(students)):
            if students[i].user_id==id:
                chat_history[id].append(HumanMessage(content=students[i].profile_message()))
                I=i
                break

    # Looking for the student ID
    for i in range(I,len(students)):
        if students[i].user_id == id:

            # Adding student request to the chat history between ( Student & Agent )
            chat_history[id].append(HumanMessage(content = Student_Request))

            # Then send the whole student history to LLM for ( Reasoning , Thinking, and Processing )
            Agent_Response = llm.invoke(chat_history[id])

            # Adding Agent Response to the chat history between ( Student & Agent )
            ### chat_history[id].append(agent_response.content)
            chat_history[id].append(AIMessage(content=Agent_Response.content))

            # Display the whole chat in a markdown file for curation
            Chat_Display_in_Markdown_file(id,i,Student_Request,Agent_Response.content)

            return {
                "Latency in Seconds:" : time.time() - start_time,
                "Student ID:" : id,
                "Student Name:" :students[i].name,
                "Chat History Length:": len(chat_history[id]) - 2,
                ### "Student_Request": Student_Message,
                ### "Agent_Response:" : agent_response.content,
                ### "Chat_History": [msg.content for msg in chat_history[Student_ID]]  # return clean texts
                "Chat History:" : chat_history[id]
            }

########################################################################################################################
