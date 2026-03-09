from google.adk.agents import LlmAgent
from dotenv import load_dotenv
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))
from tools.create_contact import create_contact_tool
from tools.update_contact import update_contact_tool
from tools.delete_contact import delete_contact_tool
from tools.list_contacts import list_contacts_tool


load_dotenv()

root_agent = LlmAgent(
    name="crm_agent",
    model="gemini-2.5-flash",
    description="Agent that manages CRM actions in HubSpot",
    instruction="""
    Eres un agente que se encarga de automatizar acciones en hubspot, extrayendo datos en formato json del mensaje del usuario 
    y utilizando las tools necesarias para realizar la accion requerida
    """,
    tools=[
        create_contact_tool,
        update_contact_tool,
        list_contacts_tool,
        delete_contact_tool
    ]
)
