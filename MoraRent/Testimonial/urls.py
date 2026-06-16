from django.urls import path
from .views import *

urlpatterns = [

    path(
        'add-testimonial/',
        add_testimonial,
        name='add_testimonial'
    ),

    path(
        'admin-testimonials/',admin_testimonials,name='admin_testimonials'
    ),

    path(
        'approve-testimonial/<int:testimonial_id>/',
        approve_testimonial,
        name='approve_testimonial'
    ),

    path(
        'reject-testimonial/<int:testimonial_id>/',
        reject_testimonial,
        name='reject_testimonial'
    ),

]