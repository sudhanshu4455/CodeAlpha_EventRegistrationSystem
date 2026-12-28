from django.urls import path
from . import views
urlpatterns = [
 path("",views.home,name="home"),
 path("events/<int:event_id>/",views.event_detail,name="event_detail"),
 path("events/<int:event_id>/register/",views.register_event,name="register_event"),
 path("registrations/<str:username>/",views.my_registrations,name="my_registrations"),
 path("registrations/<int:registration_id>/cancel/",views.cancel_registration,name="cancel_registration"),
 path("api/events/",views.api_events,name="api_events"),
 path("api/events/<int:event_id>/",views.api_event_detail,name="api_event_detail"),
 path("api/events/<int:event_id>/register/",views.api_register,name="api_register"),
 path("api/users/<str:username>/registrations/",views.api_user_registrations,name="api_user_registrations"),
 path("api/registrations/<int:registration_id>/cancel/",views.api_cancel_registration,name="api_cancel_registration"),
]
