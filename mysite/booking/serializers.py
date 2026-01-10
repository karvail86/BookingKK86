from .models import (UserProfile,City,Country,Room,RoomImg,Review,
                     Service,Hotel,HotelImage,Booking)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'country')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class CountryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name', 'country_img']

class UserProfileNameSerializer(serializers.ModelSerializer):
    country = CountryNameSerializer()
    class Meta:
        model = UserProfile
        fields = ['first_name','user_img','country']

class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'user_img', 'role_user']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']



class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_img']

class CityNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']

class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['hotel_img']

class HotelListSerializer(serializers.ModelSerializer):
    city = CityNameSerializer()
    hotel_imgs = HotelImageSerializer(many=True, read_only=True)
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'city', 'hotel_imgs','street','hotel_service','hotel_stars']


class CityDetailSerializer(serializers.ModelSerializer):
    hotel_city = HotelListSerializer(read_only=True,many=True)
    class Meta:
        model = City
        fields = ['city_name', 'hotel_city']

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_img', 'service_name']

class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

class RoomCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'
class ReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%H')
    user = UserProfileNameSerializer()
    class Meta:
        model = Review
        fields = ['user', 'comment', 'created_date']

class HotelDetailSerializer(serializers.ModelSerializer):
    city = CityNameSerializer()
    country = CountrySerializer()
    hotel_imgs = HotelImageSerializer(many=True, read_only=True)
    hotel_service = ServiceSerializer(many=True)
    hotel_room = RoomListSerializer(many=True, read_only=True)
    review_hotel = ReviewSerializer(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_person = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['hotel_name', 'street','country','city','hotel_imgs','hotel_service','hotel_stars',
                  'description', 'postal_code', 'hotel_room','get_avg_rating', 'get_count_person','review_hotel']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_person(self, obj):
        return obj.get_count_person()

class HotelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'

class RoomImgSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImg
        fields = ['room_img']

class RoomDetailSerializer(serializers.ModelSerializer):
    room_photo = RoomImgSerializer(many=True,read_only=True)
    class Meta:
        model = Room
        fields = '__all__'





class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
