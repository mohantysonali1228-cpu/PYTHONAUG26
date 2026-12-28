
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token

from .serializers import RegisterSerializer
from .models import UseProfile


# REGISTER API

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()

        UseProfile.objects.create(
            user=user,
            address=request.data.get('address'),
            gender=request.data.get('gender')
        )

        return Response({
            'status': True,
            'message': 'Registration successful',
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
        'user_id': user.id,
        'username': user.username,
        'email': user.email
    }, status=status.HTTP_200_OK)


# PROFILE API

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):

    user = request.user

    user_profile, created = UseProfile.objects.get_or_create(
        user=user
    )

    return Response({
        'status': True,
        'message': 'Profile fetched successfully',

        'user_id': user.id,
        'username': user.username,
        'email': user.email,

        'gender': user_profile.gender,
        'phone': user_profile.phone,
        'address': user_profile.address,
        'city': user_profile.city,
        'district': user_profile.district,
        'state': user_profile.state,
        'country': user_profile.country

    }, status=status.HTTP_200_OK)


# UPDATE PROFILE API

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_user_profile(request, user_id):

    try:
        user = User.objects.get(id=user_id)
        profile = user.profile

    except User.DoesNotExist:
        return Response({
            'status': False,
            'message': 'User not found'
        }, status=status.HTTP_404_NOT_FOUND)

    except UseProfile.DoesNotExist:
        return Response({
            'status': False,
            'message': 'User profile not found'
        }, status=status.HTTP_404_NOT_FOUND)

    # Check logged-in user
    if request.user.id != user_id:
        return Response({
            'status': False,
            'message': 'Not allowed to edit another user profile'
        }, status=status.HTTP_403_FORBIDDEN)

    # Get gender
    gender = request.data.get('gender')

    # Validate gender
    if gender is not None and gender not in UseProfile.Gender.values:
        return Response({
            'status': False,
            'message': 'Invalid gender. Select male, female or other.'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Update profile fields
    profile.gender = request.data.get('gender', profile.gender)
    profile.phone = request.data.get('phone', profile.phone)
    profile.address = request.data.get('address', profile.address)
    profile.city = request.data.get('city', profile.city)
    profile.district = request.data.get('district', profile.district)
    profile.state = request.data.get('state', profile.state)
    profile.country = request.data.get('country', profile.country)

    # Save updated profile
    profile.save()

    return Response({
        'status': True,
        'message': 'Profile updated successfully',

        'user_id': user.id,
        'username': user.username,
        'email': user.email,

        'gender': profile.gender,
        'phone': profile.phone,
        'address': profile.address,
        'city': profile.city,
        'district': profile.district,
        'state': profile.state,
        'country': profile.country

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
