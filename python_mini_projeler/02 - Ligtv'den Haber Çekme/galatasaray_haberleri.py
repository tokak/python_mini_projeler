import feedparser

print("TRT Spor Haberleri\n")

rss_url = "https://www.trtspor.com.tr/rss"
haberler = feedparser.parse(rss_url)

for i, haber in enumerate(haberler.entries[:10], start=1):
    print(i, haber.title)
    print(" ", haber.link, "\n")
