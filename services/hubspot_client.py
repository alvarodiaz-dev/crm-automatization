import requests
import os
from dotenv import load_dotenv
from typing import Literal
load_dotenv()

HUBSPOT_TOKEN = os.getenv("HUBSPOT_TOKEN")

BASE_URL = "https://api.hubapi.com"

headers = {
    "Authorization": f"Bearer {HUBSPOT_TOKEN}",
    "Content-Type": "application/json"
}

def create_contact(email, firstname, lastname, phone, lead_status):
    url = f"{BASE_URL}/crm/v3/objects/contacts"
    data = {
        "properties": {
            "email": email,
            "firstname": firstname,
            "lastname": lastname,
            "phone": phone,
            "hs_lead_status": lead_status
        }
    }
    
    response = requests.post(url, headers=headers, json=data, verify=False) 
    
    if response.status_code in [200, 201]:
        return response.json()
    else:
        return f"Error {response.status_code}: {response.text}"
    
def update_contact(email, properties_to_update):
    url = f"{BASE_URL}/crm/v3/objects/contacts/{email}?idProperty=email"
    
    data = {
        "properties": properties_to_update
    }
    
    response = requests.patch(url, headers=headers, json=data, verify=False) 
    
    if response.status_code in [200, 201]:
        return response.json()
    else:
        return f"Error {response.status_code}: {response.text}"
    
def delete_contact(email):
    """Elimina un contacto usando su email."""
    url = f"{BASE_URL}/crm/v3/objects/contacts/{email}?idProperty=email"
    response = requests.delete(url, headers=headers, verify=False)
    
    if response.status_code == 204:
        return {"status": "success", "message": f"Contacto {email} eliminado correctamente."}
    else:
        return {"error": f"Error {response.status_code}: {response.text}"}

def get_all_contacts(limit=10):
    """Obtiene una lista de contactos (por defecto 10 para no saturar a la IA)."""
    url = f"{BASE_URL}/crm/v3/objects/contacts?limit={limit}&properties=email,firstname,lastname,hs_lead_status"
    response = requests.get(url, headers=headers,verify=False)
    
    if response.status_code == 200:
        data = response.json()
        total_returned = len(data.get("results", []))
        return {"total_in_this_page": total_returned, "contacts": data.get("results")}
    else:
        return {"error": f"Error {response.status_code}: {response.text}"}

def get_contact_by_email(email):
    """Obtiene todos los detalles de un contacto específico."""
    properties = "email,firstname,lastname,phone,hs_lead_status,company"
    url = f"{BASE_URL}/crm/v3/objects/contacts/{email}?idProperty=email&properties={properties}"
    response = requests.get(url, headers=headers,verify=False)
    
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"Error {response.status_code}: Contacto no encontrado o error en la API."}