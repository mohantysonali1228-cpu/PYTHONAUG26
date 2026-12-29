
from django.contrib.auth import authenticate

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from .models import Blog
from .models import UserProfile
from .serializers import RegisterSerializer, UserProfileSerializer
from .serializers import BlogSerializer


# USER REGISTRATION API

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():

        user = serializer.save()

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': 'User registered successfully',
            'token': token.key,
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# USER LOGIN API

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):

    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(
        username=username,
        password=password
    )

    if user:

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': 'Login successful',
            'token': token.key,
            'username': user.username
        }, status=status.HTTP_200_OK)

    return Response({
        'message': 'Invalid username or password'
    }, status=status.HTTP_401_UNAUTHORIZED)


# CREATE USER PROFILE API

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_profile(request):

    if UserProfile.objects.filter(user=request.user).exists():

        return Response({
            'message': 'Profile already exists'
        }, status=status.HTTP_400_BAD_REQUEST)

    serializer = UserProfileSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save(user=request.user)

        return Response({
            'message': 'Profile created successfully',
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# GET USER PROFILE API

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_profile(request):

    try:
        profile = UserProfile.objects.get(user=request.user)

    except UserProfile.DoesNotExist:

        return Response({
            'message': 'Profile not found'
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = UserProfileSerializer(profile)

    return Response({
        'message': 'Profile fetched successfully',
        'data': serializer.data
    }, status=status.HTTP_200_OK)


# UPDATE USER PROFILE API

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request):

    try:
        profile = UserProfile.objects.get(user=request.user)

    except UserProfile.DoesNotExist:

        return Response({
            'message': 'Profile not found'
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = UserProfileSerializer(
        profile,
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response({
            'message': 'Profile updated successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# CREATE BLOG API

# CREATE BLOG API

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_blog(request):

    serializer = BlogSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save(user=request.user)

        return Response({
            'message': 'Blog created successfully',
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_blogs(request):

    # blogs = Blog.objects.all().order_by('-created_at')
    blogs = Blog.objects.select_related('user').all().order_by('-created_at')

    res = BlogSerializer(blogs, many=True)

    return Response({
        'status': True,
        'message': 'Got blogs',
        'data': res.data
    })

@api_view(['GET'])
def get_blogs(request, id):
    try:
        blog = Blog.objects.get(id=id)
        res = BlogSerializer(blog)

        return Response({
            'status': True,
            'message': 'Got blog successfully',
            'data': res.data
        }, status=status.HTTP_200_OK)

    except Blog.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Blog not found'
        }, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def get_blogs_by_user(request, user_id):

    blogs = Blog.objects.filter(user_id=user_id).order_by('-created_at')
    res = BlogSerializer(blogs, many=True)

    return Response({
        'status': True,
        'message': "Got user's blogs successfully",
        'data': res.data
    })