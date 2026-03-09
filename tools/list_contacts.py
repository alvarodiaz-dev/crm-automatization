from services.hubspot_client import get_all_contacts, get_contact_by_email

def list_contacts_tool(limit: int = 10) -> dict:
    """
    Muestra una lista de los contactos registrados en el CRM y cuenta cuántos hay.
    Útil cuando el usuario pregunta "¿Cuántos contactos hay?" o "¿Cuáles son mis contactos?".
    
    Args:
        limit: [OPCIONAL] El número máximo de contactos a traer. Por defecto es 10.
    """
    return get_all_contacts(limit)

def get_contact_details_tool(email: str) -> dict:
    """
    Busca y devuelve toda la información detallada de un contacto en específico.
    Útil cuando el usuario pide "datos de un contacto", "información de", o "busca a".
    
    Args:
        email: [OBLIGATORIO] El correo electrónico del contacto a consultar.
    """
    return get_contact_by_email(email)