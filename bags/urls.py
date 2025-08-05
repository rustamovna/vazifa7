from django.urls import path
# from .views import  BagListCreateView, BagRetrieveUpdateDeleteView
# from .views import BagListCreateAPIView, BagDetailAPIView
from .views import bag_list_create_fbv, bag_detail_fbv

urlpatterns = [
    path('bags/', bag_list_create_fbv, name='bag-list-create'),
    path('bags/<int:pk>/', bag_detail_fbv, name='bag-detail'),
    # path('bags/', BagListCreateAPIView.as_view(), name='bag-list-create'),
    # path('bags/<int:pk>/', BagDetailAPIView.as_view(), name='bag-detail'),
    # path('generic/', BagListCreateView.as_view(), name='generic_bags'),
    # path('generic/<int:pk>/', BagRetrieveUpdateDeleteView.as_view(), name='generic'),

]