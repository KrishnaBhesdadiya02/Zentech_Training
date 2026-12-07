import scrapy


class HindustanTimesSpider(scrapy.Spider):
    name = "hindustan_times"
    allowed_domains = ["www.hindustantimes.com"]
    start_urls = ["https://www.hindustantimes.com/cities/delhi-news/"]

    # StackOverflow
    custom_settings = {
        "DEPTH_PRIORITY": 1,
        "SCHEDULER_DISK_QUEUE": "scrapy.squeues.PickleFifoDiskQueue",  #defines how Scrapy stores and orders pending requests on your hard drive
        "SCHEDULER_MEMORY_QUEUE": "scrapy.squeues.FifoMemoryQueue",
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
            next_page = response.css(f"div.listPagination a[data-page='{current_page + 1}']::attr(href)").getall()

            for page in next_page:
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

        yield {
            "Article_Title": title or response.meta.get("listing_title", ""),
            "Article_URL": response.url,
            "Author_Name": author,
            "Published_Date": published_date ,
            "Article_Description": description,
            "Article_Content": article_content,
            "News_Category": response.meta.get("category", ""),
            "Featured_Image_URL": response.urljoin(image_url) if image_url else ""
        }




















 # img_url = news.css("figure a::attr(href)").get(default="")

# "Image_Url" : response.urljoin(img_url) if img_url else "",

#       print("Status:", response.status)

        # container = response.css("div.educationPage")

        # print("Education Page:", len(container))

        # news = container.css("#dataHolder div.cartHolder")

        # print("Total News:", len(news))

        # for item in news:
        #     print(item.css("h2.hdg3 a::text").get())

# sides = ["leftCol","centerCol","rightCol"]
        # for side in ["leftCol","centerCol","rightCol"]:
        #     for news in response.css(f"div.topRow div.{side}"):
        #         for j in ["div.stackCard","div.rightCard"]:
        #             for i in news.css(f"{j}"):  #centerCol and rightCol are not having stackCard
        #                 title = news.css("h3 a::text").get()
        #                 ArticalUrl = news.css("h3 a::attr(href)").get()
        #                 yield{
        #                     # "side" : side, 
        #                     "Title" : title.strip() if title else None,
        #                     "Artical_Url": response.urljoin(ArticalUrl) if ArticalUrl else None,
        #                 }
        # .\scrapy_env\Scripts\Activate.ps1 - to start environment.