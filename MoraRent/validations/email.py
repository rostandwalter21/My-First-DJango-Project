import re
from django.core.exceptions import ValidationError

def validate_email(value):
    pattern = r"^[a-zA-Z0-9]+([._%+\-][a-zA-Z0-9]+)*@[a-zA-Z0-9]+([.\-][a-zA-Z0-9]+)*\.[a-zA-Z]{2,6}$"

    if not re.fullmatch(pattern, value):
        raise ValidationError("L'adresse email est invalide.")

    # Vérification spécifique : extension dupliquée (.com.com, .fr.fr, etc.)
    domain = value.split("@")[1]
    extensions = re.findall(r'\.[a-zA-Z]{2,6}', domain)
    if len(extensions) >= 2 and extensions[-1] == extensions[-2]:
        raise ValidationError("Votre email est invalide.")