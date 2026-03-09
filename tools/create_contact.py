from services.hubspot_client import create_contact
from typing import Literal

def create_contact_tool(email: str, 
                        firstname: str, 
                        lastname: str, 
                        phone: int,
                        lead_status: Literal["NEW", "OPEN", "IN_PROGRESS", "UNQUALIFIED"] = "UNQUALIFIED") -> dict:
    """
    Crea un nuevo contacto en el CRM de HubSpot.
    
    Args:
        email: El correo electrónico del contacto.
        firstname: El nombre (pila) del contacto.
        lastname: El apellido del contacto.
        phone: El número telefonico del contacto.
        lead_status: El estado del prospecto en el CRM. La IA DEBE inferir este estado según el contexto del mensaje basándose en estas reglas:
            - "NEW": Usar por defecto si no se menciona el estado o si es solo un contacto general sin contexto.
            - "OPEN": Usar si la persona muestra interés inicial (ej. solicita información sobre los servicios de Renderbox Studio o pide una cotización).
            - "IN_PROGRESS": Usar si el mensaje indica que ya hay una negociación o reunión en curso.
            - "UNQUALIFIED": Usar si el mensaje indica que no es un cliente potencial, es spam o no hay interés.
    """
    result = create_contact(email, firstname, lastname, phone, lead_status)
    
    return result