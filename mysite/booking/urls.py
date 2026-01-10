from django.urls import path, include
from rest_framework.routers import SimpleRouter
from   .views import (UserProfileListARIView,UserProfileDetailARIView, RoomListAPIView,RoomDetailAPIView ,HotelListAPIView,HotelDetailAPIView,
                       CityListAPIView, CityDetailAPIView,  BookingView, ReviewView,ReviewEditView, HotelCreateView, RoomCreateView,
                      UserLoginView,UserRegisterView,LogoutView)

from rest_framework import  routers

router = SimpleRouter()
router.register(r'booking', BookingView)
router.register(r'hotel_create', HotelCreateView)
router.register(r'room_create', RoomCreateView)

urlpatterns = [
    path('', include(router.urls)),
    path('city/', CityListAPIView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city_detail'),
    path('hotel/', HotelListAPIView.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel_detail'),
    path('room/', RoomListAPIView.as_view(), name='room_list'),
    path('room/<int:pk>/', RoomDetailAPIView.as_view(), name='room_detail'),
    path('users/', UserProfileListARIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailARIView.as_view(), name='user_detail'),
    path('review/', ReviewView.as_view(), name='create_review'),
    path('review/<int:pk>/', ReviewEditView.as_view(), name='edit_review'),
    path('register/', UserRegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout')
    ]