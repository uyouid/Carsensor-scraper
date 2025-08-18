# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class CarsensorItem(scrapy.Item):
    created_at = scrapy.Field()
    maker = scrapy.Field()
    model = scrapy.Field()
    total_price = scrapy.Field()
    year = scrapy.Field()
    mileage = scrapy.Field()
    displacement = scrapy.Field()
    area = scrapy.Field()
    shop = scrapy.Field()
