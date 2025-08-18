# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface

from pymongo import MongoClient


class CarsensorPipeline:
    def __init__(self, mongo_uri, mongo_db_name, mongo_username, mongo_password, mongo_collection_name):
        self.mongo_uri = mongo_uri
        self.mongo_db_name = mongo_db_name
        self.mongo_username = mongo_username
        self.mongo_password = mongo_password
        self.mongo_collection_name = mongo_collection_name

    @classmethod
    def from_crawler(cls, crawler):
        return cls(
            mongo_uri=crawler.settings.get("MONGO_URI"),
            mongo_db_name=crawler.settings.get("MONGO_DB_NAME"),
            mongo_username=crawler.settings.get("MONGO_USERNAME"),
            mongo_password=crawler.settings.get("MONGO_PASSWORD"),
            mongo_collection_name=crawler.settings.get("MONGO_COLLECTION_NAME"),
        )

    def open_spider(self, spider):
        self.client = MongoClient(self.mongo_uri, username=self.mongo_username, password=self.mongo_password)
        self.db = self.client[self.mongo_db_name]

    def close_spider(self, spider):
        self.client.close()

    def process_item(self, item, spider):
        self.db[self.mongo_collection_name].insert_many([dict(item)])
        return item
