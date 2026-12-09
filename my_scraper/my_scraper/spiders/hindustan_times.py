import scrapy


class HindustanTimesSpider(scrapy.Spider):
    name = "hindustan_times"
    allowed_domains = ["hindustantimes.com"]
    start_urls = ["https://www.hindustantimes.com/cities/delhi-news/"]

    # StackOverflow
    custom_settings = {
        "DEPTH_PRIORITY": 1,
        "SCHEDULER_DISK_QUEUE": "scrapy.squeues.PickleFifoDiskQueue",  #defines how Scrapy stores and orders pending requests on your hard drive
        "SCHEDULER_MEMORY_QUEUE": "scrapy.squeues.FifoMemoryQueue",
        "ITEM_PIPELINES" : 
        {'scrapy.pipelines.images.ImagesPipeline': 1},
        "IMAGES_STORE": "Downloaded_images",
    }

    def parse(self, response):
        current_page = response.meta.get("page", 1)
        print(f"Scraping Listing Page: {current_page}")

        container = response.css("#dataHolder")
        
        for news in container.css("div.cartHolder"):
            title = news.css("h2.hdg3 a::text").get(default="").strip()
            news_category = news.css("div.catName a::text").get(default="").strip()
            article_url = news.css("h2.hdg3 a::attr(href)").get(default="")
           

            if article_url:

                yield response.follow(
                    article_url,
                    callback=self.parse_article,
                    meta={
                        "category": news_category,
                        "listing_title": title
                    }
                )

        # Navigation - Maximum 5 pages
        if current_page < 5:
            next_page = response.css(f"div.listPagination a[data-page='{current_page + 1}']::attr(href)").get()

            page_number = response.css(
                f'div.listPagination a[data-page="{current_page + 1}"]::attr(href)'
            ).get()

            if page_number:
                yield response.follow(
                    page_number,
                    callback=self.parse,
                    meta={"page": current_page + 1}
                )

                    

    def parse_article(self, response):

        title = response.css("h1.artTitle").xpath("string(.)").get(default="").strip()

        description = response.css("h2.artIntro").xpath("string(.)").get(default="").strip()

        author = response.css(".byLineAuthor a::text, .compSec::text").get(default="").strip()

        published_date = response.css(".artTimes span::text").get(default="").strip()

        article_content = response.css(".artContent p.content").xpath("string(.)").getall()

        article_content = "\n".join(text.strip() for text in article_content if text.strip())

        image_url = response.css("figure.artImage img::attr(src)").get(default="")
       
        full_image_url = response.urljoin(image_url) if image_url else ""

        yield {
            "Article_Title": title or response.meta.get("listing_title", ""),
            "Article_URL": response.url,
            "Author_Name": author,
            "Published_Date": published_date ,
            "Article_Description": description,
            "Article_Content": article_content,
            "News_Category": response.meta.get("category", ""),
            "Featured_Image_URL": full_image_url,
            "image_urls": [full_image_url] if full_image_url else [],
        }


