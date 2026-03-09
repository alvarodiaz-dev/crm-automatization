from typing import Literal, Optional
from services.hubspot_client import update_contact

def update_contact_tool(
    email: str, 
    firstname: Optional[str] = None, 
    lastname: Optional[str] = None, 
    phone: Optional[int] = None,
    lead_status: Optional[Literal["NEW", "OPEN", "IN_PROGRESS", "UNQUALIFIED"]] = None
) -> dict:
    """
    Actualiza un contacto EXISTENTE en el CRM de HubSpot.
    
    Args:
        email: [OBLIGATORIO] El correo electrónico del contacto que se va a actualizar.
        firstname: [OPCIONAL] El nuevo nombre del contacto.
        lastname: [OPCIONAL] El nuevo apellido.
        phone: [OPCIONAL] El nuevo número telefónico.
        lead_status: [OPCIONAL] El nuevo estado del prospecto. Reglas:
            - "NEW": Contacto general.
            - "OPEN": Muestra interés inicial (ej. solicita información sobre los servicios de Renderbox Studio).
            - "IN_PROGRESS": Negociación o reunión en curso.
            - "UNQUALIFIED": Spam o sin interés.
    """
    
    properties_to_update = {}
    
    if firstname is not None: properties_to_update["firstname"] = firstname
    if lastname is not None: properties_to_update["lastname"] = lastname
    if phone is not None: properties_to_update["phone"] = str(phone)
    if lead_status is not None: properties_to_update["hs_lead_status"] = lead_status
    
    if not properties_to_update:
        return {"error": "No se proporcionaron nuevos datos para actualizar."}

    result = update_contact(email, properties_to_update)
    return result