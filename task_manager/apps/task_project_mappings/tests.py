from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ValidationError, ObjectDoesNotExist
from django.db import IntegrityError

def success_response(data=None, message="Success", status_code=200):

    response_data = {
        "success": True,
        "status": status_code,
        "message": message
    }

    if data is not None:
        response_data['data'] = data

    return Response(response_data, status=status_code)

def error_response(message="Error", error=None, status_code=400):

    response_data = {
        "success": False,
        "status": status_code,
        "message": message,
    }

    if error is not None:
        if isinstance(error, dict):
            response_data['errors'] = error
        else:
            response_data['error'] = str(error)
    else:
        response_data['error'] = message

    return Response(response_data, status=status_code)

def created_response(data=None, message="Resource created successfully"):
    return success_response(
        data=data,
        message=message,
        status_code=status.HTTP_201_CREATED
    )

def not_found_response(message="Resource not found"):
    return error_response(
        message=message,
        status_code=status.HTTP_404_NOT_FOUND
    )

def validation_error_response(serializer_errors=None, message="Validation failed"):
    error_msg = None
    if serializer_errors and isinstance(serializer_errors, dict):
        error_fields = list(serializer_errors.keys())
        if error_fields:
            first_field = error_fields[0]
            error_msg = serializer_errors[first_field][0] if serializer_errors[first_field] else "Invalid input"
    
    return error_response(
        message=message,
        error=error_msg or message,
        status_code=status.HTTP_400_BAD_REQUEST
    )

def internal_error_response(message="Internal server error", error=None):

    return error_response(
        message=message,
        error=error,
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
    )

def handle_exception(exception, context="operation"):

    if isinstance(exception, ObjectDoesNotExist):
        return not_found_response(f"{context.capitalize()} not found")
    
    elif isinstance(exception, ValidationError):
        return error_response(
            message="Validation error",
            error=str(exception),
            status_code=status.HTTP_400_BAD_REQUEST
        )
    
    elif isinstance(exception, IntegrityError):
        return error_response(
            message="Database integrity error",
            error="Duplicate entry or constraint violation",
            status_code=status.HTTP_409_CONFLICT
        )
    
    else:
        return internal_error_response(
            message=f"Failed to complete {context}",
            error=str(exception)
        )

def deleted_response(message="Resource deleted successfully"):

    return success_response(
        message=message,
        status_code=status.HTTP_200_OK
    )

def updated_response(data=None, message="Resource updated successfully"):

    return success_response(
        data=data,
        message=message,
        status_code=status.HTTP_200_OK
    )