
from django.contrib.auth import authenticate
from django.contrib.auth.models import User

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from rest_framework.authtoken.models import Token

from .serializers import RegisterSerializer


# ================= REGISTER API =================

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()

        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            'status': True,
            'message': 'User registered successfully',
            'token': token.key,
            'username': user.username,
            'email': user.email
        }, status=status.HTTP_201_CREATED)

    return Response({
        'status': False,
        'errors': serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


# ================= LOGIN API =================

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):

    email = request.data.get('email', '').strip()
    password = request.data.get('password', '')

    if not email or not password:
        return Response({
            'status': False,
            'message': 'Please provide email and password'
        }, status=status.HTTP_400_BAD_REQUEST)

    try:
        user_obj = User.objects.get(email__iexact=email)

    except User.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Invalid email or password'
        }, status=status.HTTP_401_UNAUTHORIZED)

    user = authenticate(
        request,
        username=user_obj.username,
        password=password
    )

    if user is None:
        return Response({
            'status': False,
            'message': 'Invalid email or password'
        }, status=status.HTTP_401_UNAUTHORIZED)

    token, _ = Token.objects.get_or_create(user=user)

    return Response({
        'status': True,
        'message': 'Login successful',
        'token': token.key,
        'username': user.username,
        'email': user.email
    }, status=status.HTTP_200_OK)


# ================= PROFILE API =================

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):

    return Response({
        'status': True,
        'message': 'Profile retrieved successfully',
        'username': request.user.username,
        'email': request.user.email
    }, status=status.HTTP_200_OK)


# ================= LOGOUT API =================

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):

    request.user.auth_token.delete()

    return Response({
        'status': True,
        'message': 'Logout successful'
    }, status=status.HTTP_200_OK)
