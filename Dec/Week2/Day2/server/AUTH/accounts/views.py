from django.contrib.auth.models import User
from django.shortcuts import render
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token

from .serializers import RegisterSerializer
from.models import UseProfile


# REGISTER APi

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()

        UseProfile.objects.create(user=user)

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'status': True,
            'message': 'Registration successful',
            'token': token.key,
            'username': user.username,
            'email': user.email
        }, status=status.HTTP_201_CREATED)

    return Response({
        'status': False,
        'message': serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


# LOGIN API

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):

    username = request.data.get('username', '').strip()
    password = request.data.get('password', '')

    if not username or not password:
        return Response({
            'status': False,
            'message': 'Please provide username and password'
        }, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(
        request,
        username=username,
        password=password
    )

    if user is None:
        return Response({
            'status': False,
            'message': 'Invalid username or password'
        }, status=status.HTTP_401_UNAUTHORIZED)

    token, created = Token.objects.get_or_create(user=user)

    return Response({
        'status': True,
        'message': 'Login successful',
        'token': token.key,
        'username': user.username,
        'email': user.email
    }, status=status.HTTP_200_OK)


# PROFILE API

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):

    user = request.user
    profile = request.user.profile

    return Response({
        'status': True,
        'message': 'Profile fetched successfully',
        'username': user.username,
        'email': user.email,
        'address':profile.address,
        'gender': profile.gender

    }, status=status.HTTP_200_OK)


# LOGOUT API

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):

    request.user.auth_token.delete()

    return Response({
        'status': True,
        'message': 'Logout successful'
    }, status=status.HTTP_200_OK)



@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_user_profile(request,user_id):
    try:
        user=User.objects.get(id=user_id)
        profile=user.profile
    except User.DoesNotExist:
        return Response({
            'status':False,
            'message':'user not found'
        })
    except UseProfile.DoesNotExist:
            return Response({
                'status':False,
                'message':'user profile not found'
            })
    if  request.user.id != user_id:
         return Response({
                        'status':False,
                        'message':'Not allow to edit other user profile'
                    })
    address=request.data.get("address")
    gender=request.data.get("gender")
    if gender not in UseProfile.Gender.values:
        return("Invalid Gender")
    
    profile.address=address
    profile.gender=gender
    profile.save()



    return Response("Profile updated successfully")