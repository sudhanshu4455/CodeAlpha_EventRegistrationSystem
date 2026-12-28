import json
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import RegistrationForm
from .models import Event, Registration
User = get_user_model()

def home(request):
    events = Event.objects.annotate(registration_count=Count("registrations"))
    return render(request,"events/home.html",{"events":events})

def event_detail(request,event_id):
    event = get_object_or_404(Event,pk=event_id)
    return render(request,"events/detail.html",{"event":event,"form":RegistrationForm()})

@require_POST
def register_event(request,event_id):
    form = RegistrationForm(request.POST)
    event = get_object_or_404(Event,pk=event_id)
    if not form.is_valid():
        messages.error(request,"Enter a valid username and email.")
        return redirect("event_detail",event_id=event_id)
    username,email = form.cleaned_data["username"],form.cleaned_data["email"]
    with transaction.atomic():
        event = Event.objects.select_for_update().get(pk=event_id)
        if event.registrations.count() >= event.capacity:
            messages.error(request,"Sorry, this event is full.")
            return redirect("event_detail",event_id=event_id)
        user,created = User.objects.get_or_create(username=username,defaults={"email":email})
        if not created and user.email and user.email.lower() != email.lower():
            messages.error(request,"This username is associated with another email.")
            return redirect("event_detail",event_id=event_id)
        reg,created = Registration.objects.get_or_create(event=event,user=user)
    messages.success(request,"Registration successful!" if created else "You are already registered.")
    return redirect("my_registrations",username=username)

def my_registrations(request,username):
    user = get_object_or_404(User,username=username)
    regs = user.event_registrations.select_related("event")
    return render(request,"events/registrations.html",{"registrations":regs,"username":username})

@require_POST
def cancel_registration(request,registration_id):
    reg = get_object_or_404(Registration,pk=registration_id)
    username = reg.user.username
    reg.delete()
    messages.success(request,"Registration cancelled.")
    return redirect("my_registrations",username=username)

def api_events(request):
    events = Event.objects.annotate(n=Count("registrations"))
    return JsonResponse({"events":[{"id":e.id,"title":e.title,"description":e.description,"venue":e.venue,"event_date":e.event_date.isoformat(),"capacity":e.capacity,"available_seats":max(0,e.capacity-e.n)} for e in events]})

def api_event_detail(request,event_id):
    e = get_object_or_404(Event,pk=event_id)
    return JsonResponse({"id":e.id,"title":e.title,"description":e.description,"venue":e.venue,"event_date":e.event_date.isoformat(),"capacity":e.capacity,"available_seats":e.available_seats})

@require_POST
def api_register(request,event_id):
    try:
        data=json.loads(request.body or "{}")
        username=str(data.get("username","")).strip()
        email=str(data.get("email","")).strip()
        if not username or "@" not in email:
            return JsonResponse({"error":"Valid username and email are required."},status=400)
    except (json.JSONDecodeError,AttributeError):
        return JsonResponse({"error":"Send valid JSON."},status=400)
    event=get_object_or_404(Event,pk=event_id)
    with transaction.atomic():
        event=Event.objects.select_for_update().get(pk=event_id)
        if event.registrations.count() >= event.capacity:
            return JsonResponse({"error":"Event is full."},status=409)
        user,created=User.objects.get_or_create(username=username,defaults={"email":email})
        if not created and user.email and user.email.lower()!=email.lower():
            return JsonResponse({"error":"Username belongs to another email."},status=409)
        reg,created=Registration.objects.get_or_create(event=event,user=user)
    return JsonResponse({"message":"Registered." if created else "Already registered.","registration_id":reg.id},status=201 if created else 200)

def api_user_registrations(request,username):
    user=get_object_or_404(User,username=username)
    regs=user.event_registrations.select_related("event")
    return JsonResponse({"username":username,"registrations":[{"registration_id":r.id,"event_id":r.event_id,"event":r.event.title,"venue":r.event.venue,"event_date":r.event.event_date.isoformat()} for r in regs]})

@require_POST
def api_cancel_registration(request,registration_id):
    reg=get_object_or_404(Registration,pk=registration_id)
    reg.delete()
    return JsonResponse({"message":"Registration cancelled."})
