import scrapy
import csv
from scrapy.crawler import CrawlerProcess

class CountriesSpider(scrapy.Spider):
    name = "countries"
    allowed_domains = ["www.worldometers.info", "web.archive.org"]
    start_urls = [
        "https://web.archive.org/web/20250811123107/https://www.worldometers.info/world-population/population-by-country/"
    ]

    custom_settings = {
        "ROBOTSTXT_OBEY": False,
        "CONCURRENT_REQUESTS": 8,
        "DOWNLOAD_DELAY": 0.5,
    }

    def __init__(self):
        super().__init__()
        # Mở file CSV để ghi dữ liệu
        self.file = open("population11.csv", "w", newline="", encoding="utf-8")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["country", "year", "population"])

    def parse(self, response):
        # Lấy danh sách quốc gia + link chi tiết
        countries = response.xpath("//table[contains(@class,'table')]/tbody/tr/td[2]/a")
        for country in countries:
            name = country.xpath(".//text()").get()
            link = country.xpath(".//@href").get()
            if link and name:
                yield response.follow(
                    link,
                    callback=self.parse_country,
                    meta={"country_name": name.strip()}
                )

    def parse_country(self, response):
        country_name = response.meta["country_name"]

        # Lấy bảng "Population by Year" trong trang chi tiết
        rows = response.xpath("//table[contains(@class,'table')]/tbody/tr")
        for row in rows:
            year = row.xpath("td[1]/text()").get()
            population = row.xpath("td[2]/@data-order").get()  # dùng data-order để lấy số nguyên
            if year and population:
                try:
                    year_int = int(year.strip())
                    pop_int = int(population.strip())
                    self.writer.writerow([country_name, year_int, pop_int])
                    yield {
                        "country": country_name,
                        "year": year_int,
                        "population": pop_int
                    }
                except ValueError:
                    continue  # nếu parse lỗi thì bỏ qua

    def closed(self, reason):
        self.file.close()


# Chạy spider
if __name__ == "__main__":
    process = CrawlerProcess()
    process.crawl(CountriesSpider)
    process.start()