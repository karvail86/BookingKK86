from django.db import models
from  django.contrib.auth.models import  AbstractUser
from django.core.validators import MinValueValidator,MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class Country(models.Model):
    country_img = models.ImageField(upload_to="country_img", blank=True, null=True)
    country_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.country_name

class UserProfile(AbstractUser):
    age = models.PositiveIntegerField(validators=[MaxValueValidator(80),
                                                  MinValueValidator(18)], null=True, blank=True)
    user_img = models.ImageField(upload_to='user_photo', blank=True, null=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    register_date = models.DateTimeField(auto_now_add=True)
    RoleChoices = (
    ('client','client'),
    ('owner','owner')
    )
    role_user = models.CharField(max_length=20, choices=RoleChoices, default='client')

    def __str__(self):
        return f'{self.first_name},{self.last_name}'


class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE , default=True)
    city_name = models.CharField(max_length=100)
    city_img = models.ImageField(upload_to="city_img")

    def __str__(self):
        return self.city_name

class Service(models.Model):
    service_img = models.ImageField(upload_to="service_img")
    service_name = models.CharField(max_length=50)

    def __str__(self):
        return self.service_name

class Hotel(models.Model):
    hotel_name = models.CharField(max_length=50)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE , related_name='hotel_city')
    street = models.CharField(max_length=100)
    postal_code = models.PositiveIntegerField(verbose_name='очтовый индекс')
    hotel_stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1,6)])
    description = models.TextField()
    hotel_service = models.ManyToManyField(Service)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.hotel_name

    def get_avg_rating(self):
        reviews = self.review_hotel.all()
        if reviews.exists():
          return round(sum([i.rating for i in reviews]) / reviews.count(), 1)
        return 0

    def get_count_person(self):
        return self.review_hotel.count()


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_room')
    room_number = models.PositiveSmallIntegerField()
    price = models.PositiveSmallIntegerField(null=True)
    RoomTypeChoices = (
    ('Люкс','Люкс'),
    ('Полулюкс','Полулюкс'),
    ('Семейный','Семейный'),
    ('Эконом','Эконом'),
    ('Одноместный','Одноместный')
    )
    room_type = models.CharField(max_length=30, choices=RoomTypeChoices)
    RoomStatusChoices = (
    ('Занят','Занят'),
    ('Забронирован','Забронирован'),
    ('Свободен','Свободен')
    )
    room_status = models.CharField(max_length=30 , choices=RoomStatusChoices)
    description = models.TextField()

    def __str__(self):
        return f'{self.room_number},{self.hotel}'


class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_imgs')
    hotel_img= models.ImageField(upload_to="hotel_images/")

    def __str__(self):
        return f'{self.hotel},{self.hotel_img}'

class RoomImg(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='room_photo')
    room_img = models.ImageField()

    def __str__(self):
        return f'{self.room}, {self.room_img}'

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='review_hotel')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1,11)])
    comment = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.hotel},{self.user}'

class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, { self.hotel},{self.room}'
