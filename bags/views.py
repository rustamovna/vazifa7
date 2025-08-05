from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Bag
from .serializers import BagSerializer
from rest_framework.pagination import PageNumberPagination
from rest_framework.views import APIView
from rest_framework.generics import GenericAPIView
from rest_framework import status
from django.shortcuts import get_object_or_404




# Create your views here.

### Function Based Views (FBV)
@api_view(['GET', 'POST'])
def bag_list_create_fbv(request):
    if request.method == 'GET':
        query = request.GET.get('search')
        bags = Bag.objects.all()
        if query:
            bags = bags.filter(name__icontains=query)

        paginator = PageNumberPagination()
        paginator.page_size = 3
        result_page = paginator.paginate_queryset(bags, request)
        serializer = BagSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

    elif request.method == 'POST':
        serializer = BagSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def bag_detail_fbv(request, pk):
    try:
        bag = Bag.objects.get(pk=pk)
    except Bag.DoesNotExist:
        return Response({'error': 'Bag topilmadi'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = BagSerializer(bag)
        return Response(serializer.data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = BagSerializer(bag, data=request.data, partial=(request.method == 'PATCH'))
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        bag.delete()
        return Response({'message': 'Bag o‘chirildi'}, status=status.HTTP_204_NO_CONTENT)



### APIView
# class BagListCreateAPIView(APIView):
#     def get(self, request):
#         query = request.GET.get('search')
#         bags = Bag.objects.all()
#         if query:
#             bags = bags.filter(name__icontains=query)

#         paginator = PageNumberPagination()
#         paginator.page_size = 3
#         result_page = paginator.paginate_queryset(bags, request)
#         serializer = BagSerializer(result_page, many=True)
#         return paginator.get_paginated_response(serializer.data)

#     def post(self, request):
#         serializer = BagSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class BagDetailAPIView(APIView):
#     def get_object(self, pk):
#         return get_object_or_404(Bag, pk=pk)

#     def get(self, request, pk):
#         bag = self.get_object(pk)
#         serializer = BagSerializer(bag)
#         return Response(serializer.data)

#     def put(self, request, pk):
#         bag = self.get_object(pk)
#         serializer = BagSerializer(bag, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, pk):
#         bag = self.get_object(pk)
#         bag.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


### GenericAPIView
# class BagListCreateView(GenericAPIView):
#     queryset = Bag.objects.all()
#     serializer_class = BagSerializer

#     def get(self, request):
#         search = request.GET.get("search")
#         bags = self.get_queryset()
#         if search:
#             bags = bags.filter(name__icontains=search)

#         serializer = self.get_serializer(bags, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     def post(self, request):
#         serializer = self.get_serializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class BagRetrieveUpdateDeleteView(GenericAPIView):
#     queryset = Bag.objects.all()
#     serializer_class = BagSerializer

#     def get_object(self, pk):
#         try:
#             return Bag.objects.get(pk=pk)
#         except Bag.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         bag = self.get_object(pk)
#         if not bag:
#             return Response({"error": "Topilmadi"}, status=status.HTTP_404_NOT_FOUND)

#         serializer = self.get_serializer(bag)
#         return Response(serializer.data)

#     def put(self, request, pk):
#         bag = self.get_object(pk)
#         if not bag:
#             return Response({"error": "Topilmadi"}, status=status.HTTP_404_NOT_FOUND)

#         serializer = self.get_serializer(bag, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, pk):
#         bag = self.get_object(pk)
#         if not bag:
#             return Response({"error": "Topilmadi"}, status=status.HTTP_404_NOT_FOUND)

#         bag.delete()
#         return Response({"message": "O‘chirildi"}, status=status.HTTP_204_NO_CONTENT)