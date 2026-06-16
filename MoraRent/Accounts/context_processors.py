from .models import Profil

def profil_global(request):
    profil = None
    if request.user.is_authenticated:
        try:
            profil = Profil.objects.get(user=request.user)
        except Profil.DoesNotExist:
            pass
    return {
        'profil_global': profil
    }