from services.hubspot_client import delete_contact

def delete_contact_tool(email: str) -> dict:
    """
    Elimina un contacto del CRM de HubSpot.
    
    Args:
        email: [OBLIGATORIO] El correo electrónico del contacto que se desea eliminar.
    """
    return delete_contact(email)