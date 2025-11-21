import scrapy
import json
from film.items import FilmItem

class FilmspiderSpider(scrapy.Spider):
    name = "filmspider"
    allowed_domains = ["www.scrapethissite.com"]
    start_urls = ["https://www.scrapethissite.com/pages/ajax-javascript/"]

    def parse(self, response):
        year_ids = ['2015', '2014', '2013', '2012', '2011', '2010']

        # j'ai essayer d'extraire les years ID avec response.css('a.year-link::attr(id)').getall()
        # mais j'ai pas réussi

        # Headers nécessaires pour simuler la requête AJAX
        ajax_headers = {
            'X-Requested-With': 'XMLHttpRequest',
        }
        base_url = "https://www.scrapethissite.com"
        
    
        for year in year_ids:
            ajax_path = f'/pages/ajax-javascript/?year={year}&ajax=true'
            ajax_full_url = base_url + ajax_path
            
            yield scrapy.Request(
                url=ajax_full_url, 
                callback=self.parse_movie_data,
                meta={'movie_year': year},
                headers=ajax_headers
            )

    def parse_movie_data(self, response):
        current_year = response.meta.get('movie_year')
        try:
            data = json.loads(response.text)
        except json.JSONDecodeError:
            self.logger.error("Erreur de décodage JSON pour l'URL: %s", response.url)
            return

        for movie in data:
            item = FilmItem() 
            
            item['year'] = current_year 
            item['title'] = movie.get('title')
            item['nominations'] = movie.get('nominations')
            item['awards'] = movie.get('awards')
            item['best_picture'] = movie.get('best_picture')
            
            yield item