from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Artist
from .serializers import ArtistSerializer

from django.db.models import Q
from django.core.paginator import Paginator, EmptyPage


@api_view(['POST'])
def create_artist(request):

    serializer = ArtistSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response({
            "message": "Artist created successfully",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET'])
def get_artists(request):

    artists = Artist.objects.all()

    search = request.GET.get('search')

    if search:
        artists = artists.filter(
            Q(artist_name__icontains=search) |
            Q(email__icontains=search) |
            Q(category__icontains=search)
        )


    category = request.GET.get('category')

    if category:
        artists = artists.filter(category__iexact=category)


    availability = request.GET.get('is_available')

    if availability is not None:

        if availability.lower() == 'true':
            artists = artists.filter(is_available=True)

        elif availability.lower() == 'false':
            artists = artists.filter(is_available=False)

        else:
            return Response({
                "error": "is_available must be true or false"
            }, status=status.HTTP_400_BAD_REQUEST)

   
    min_rate = request.GET.get('min_rate')
    max_rate = request.GET.get('max_rate')

    try:

        if min_rate is not None:
            artists = artists.filter(
                hourly_rate__gte=float(min_rate)
            )

        if max_rate is not None:
            artists = artists.filter(
                hourly_rate__lte=float(max_rate)
            )

        if min_rate is not None and max_rate is not None:

            if float(min_rate) > float(max_rate):
                return Response({
                    "error": "Minimum rate cannot exceed maximum rate"
                }, status=status.HTTP_400_BAD_REQUEST)

    except ValueError:
        return Response({
            "error": "Hourly rate must be a valid number"
        }, status=status.HTTP_400_BAD_REQUEST)

  
    sort_by = request.GET.get('sort_by', 'artist_name')
    order = request.GET.get('order', 'asc')

    allowed_fields = [
        'artist_name',
        'hourly_rate',
        'experience',
        'rating'
    ]

    if sort_by not in allowed_fields:
        return Response({
            "error": "Invalid sorting field"
        }, status=status.HTTP_400_BAD_REQUEST)

    if order == 'desc':
        sort_by = '-' + sort_by

    elif order != 'asc':
        return Response({
            "error": "Order must be asc or desc"
        }, status=status.HTTP_400_BAD_REQUEST)

    artists = artists.order_by(sort_by, 'id')


    try:

        page_size = int(request.GET.get('page_size', 10))
        page_number = int(request.GET.get('page', 1))

        if page_size < 1 or page_number < 1:
            raise ValueError

    except ValueError:
        return Response({
            "error": "Page and page_size must be positive integers"
        }, status=status.HTTP_400_BAD_REQUEST)

    paginator = Paginator(artists, page_size)

    try:
        page_obj = paginator.page(page_number)

    except EmptyPage:
        return Response({
            "error": "Page not found"
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = ArtistSerializer(page_obj, many=True)


    return Response({

        "total_records": paginator.count,
        "total_pages": paginator.num_pages,
        "current_page": page_number,
        "page_size": page_size,

        "next_page": page_number + 1
        if page_obj.has_next() else None,

        "previous_page": page_number - 1
        if page_obj.has_previous() else None,

        "data": serializer.data

    }, status=status.HTTP_200_OK)



# EDIT
@api_view(['PUT'])
def edit_artist(request, id):

    try:
        artist = Artist.objects.get(id=id)

    except Artist.DoesNotExist:
        return Response({
            "message": "Artist not found",
            "status": False
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = ArtistSerializer(
        artist,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response({
            "message": "Artist updated successfully",
            "status": True,
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    return Response({
        "message": "Artist update failed",
        "status": False,
        "errors": serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


# DELETE 
@api_view(['DELETE'])
def delete_artist(request, id):

    try:
        artist = Artist.objects.get(id=id)

    except Artist.DoesNotExist:
        return Response({
            "message": "Artist not found",
            "status": False
        }, status=status.HTTP_404_NOT_FOUND)

    artist.delete()

    return Response({
        "message": "Artist deleted successfully",
        "status": True
    }, status=status.HTTP_200_OK)
