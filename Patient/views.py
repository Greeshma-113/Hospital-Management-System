from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response


# ---------------- Templates ----------------

def patient(request):
    return render(request, "patient.html")


def patient_details(request):
    return render(request, "patient_details.html")


def patient_report(request):
    return render(request, "patient_report.html")


def patient_bill(request):
    return render(request, "patient_bill.html")


# ---------------- Dynamic URLs ----------------

def patient_id(request, id):
    return HttpResponse(f"Patient ID : {id}")


def patient_name(request, name):
    return HttpResponse(f"Patient Name : {name}")


# ---------------- REST APIs ----------------

@api_view(['GET'])
def patient_api(request):
    return Response({
        "message": "Welcome to Patient API"
    })


@api_view(['GET'])
def patient_details_api(request):
    return Response({
        "patient_id": "P201",
        "patient_name": "Rahul Sharma",
        "age": 28,
        "gender": "Male",
        "disease": "Viral Fever"
    })


@api_view(['POST'])
def add_patient(request):
    return Response({
        "message": "Patient Added Successfully"
    })


@api_view(['PUT'])
def update_patient(request):
    return Response({
        "message": "Patient Updated Successfully"
    })


@api_view(['DELETE'])
def delete_patient(request):
    return Response({
        "message": "Patient Deleted Successfully"
    })