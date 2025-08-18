import os
from datetime import UTC, datetime

import scrapy

from carsensor.items import CarsensorItem


class CarsensorSpider(scrapy.Spider):
    name = "carsensor"
    allowed_domains = [os.getenv("ALLOWED_DOMAIN")]
    start_urls = [os.getenv("SCRAPING_TARGET_URL")]

    def parse(self, response):
        created_at = datetime.now(UTC)
        cars = response.xpath("//div[contains(@class, 'cassetteWrap')]")
        for car in cars:
            item = CarsensorItem()
            item["created_at"] = created_at
            item["maker"] = car.xpath(".//div[@class='cassetteMain__carInfoContainer']/p[1]/text()").get()
            item["model"] = car.xpath(".//h3[@class='cassetteMain__title']/a/text()").get()
            item["total_price"] = car.xpath(".//span[@class='totalPrice__mainPriceNum']/text()").get()
            item["year"] = car.xpath(".//dl[@class='specList']/div[1]/dd/span[1]/text()").get()
            item["mileage"] = car.xpath(".//dl[@class='specList']/div[2]/dd/span[1]/text()").get()
            item["displacement"] = car.xpath(".//dl[@class='specList']/div[7]/dd/text()").get().replace("CC", "")
            item["area"] = (
                car.xpath(".//div[@class='cassetteSub__area']/p[1]/text()").get()
                + car.xpath(".//div[@class='cassetteSub__area']/p[2]/text()").get()
            )
            item["shop"] = car.xpath(".//p[@class='js_shop']/a/text()").get()

            yield item
