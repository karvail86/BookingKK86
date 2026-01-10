from .models import Country,City,Service,Hotel,Room
from modeltranslation.translator import TranslationOptions,register

@register(City)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Service)
class GenreTranslationOptions(TranslationOptions):
    fields = ('service_name',)

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(Hotel)
class DirectorTranslationOptions(TranslationOptions):
    fields = ('hotel_name', 'street', 'description','country', 'city')

@register(Room)
class ActorTranslationOptions(TranslationOptions):
    fields = ('description','hotel')

