import scrapy

class CountriesSpider(scrapy.Spider):
    name = "countries1"
    allowed_domains = ["web.archive.org"]
    start_urls = [
        "https://web.archive.org/web/20250811123107/https://www.worldometers.info/world-population/population-by-country/"
    ]

    def parse(self, response):
        # Lấy danh sách quốc gia + link chi tiết
        tieude = response.xpath("//h1/text()").get()
        yield {"tieude":tieude}
                   


                

  


