import re
from django.core.exceptions import ValidationError

def validate_human_name(value):
    # autorise lettres + espaces + ' + - + accents
    if not re.fullmatch(r"[a-zA-ZÀ-ÿ'’\- ]+", value):
        raise ValidationError(
            "Le nom ne doit contenir que des lettres, espaces, tirets ou apostrophes."
        )