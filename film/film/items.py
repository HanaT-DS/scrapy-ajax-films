import scrapy

class FilmItem(scrapy.Item):
    title = scrapy.Field()
    year = scrapy.Field() 
    nominations = scrapy.Field()
    awards = scrapy.Field()
    best_picture = scrapy.Field()


   
