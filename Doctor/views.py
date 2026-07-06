from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response


# ---------------- Templates ----------------

def doctor(request):
    return render(request, "doctor.html")


def doctor_details(request):
    return render(request, "doctor_details.html")


def doctor_profile(request):
    return render(request, "doctor_profile.html")


def doctor_contact(request):
    return render(request, "doctor_contact.html")


# ---------------- Dynamic URLs ----------------

def doctor_id(request, id):
    return HttpResponse(f"Doctor ID : {id}")


def doctor_name(request, name):
    return HttpResponse(f"Doctor Name : {name}")


# ---------------- REST APIs ----------------

@api_view(['GET'])
def doctor_api(request):
    return Response({
        "message": "Welcome to Doctor API"
    })


@api_view(['GET'])
def doctor_details_api(request):
    return Response({
        "doctor_id": "D101",
        "doctor_name": "Dr. Ramesh Kumar",
        "specialization": "Cardiologist",
        "experience": "12 Years",
        "hospital": "City Hospital"
    })


@api_view(['POST'])
def add_doctor(request):
    return Response({
        "message": "Doctor Added Successfully"
    })


@api_view(['PUT'])
def update_doctor(request):
    return Response({
        "message": "Doctor Updated Successfully"
    })


@api_view(['DELETE'])
def delete_doctor(request):
    return Response({
        "message": "Doctor Deleted Successfully"
    })