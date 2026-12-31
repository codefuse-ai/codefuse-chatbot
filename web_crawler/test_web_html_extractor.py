import unittest

from web_crawler.utils.WebHtmlExtractor import WebHtmlExtractor


class TestWebHtmlExtractor(unittest.TestCase):
    def setUp(self):
        self.extractor = WebHtmlExtractor(header={"User-Agent": "test"})

    def test_relative_links_in_nested_directory(self):
        page = {
            "url": "https://example.com/docs/",
            "text": """
                <a href="guide.html">Guide</a>
                <a href="/docs/api.html">API</a>
                <a href="./guide.html">Guide again</a>
                <a href="#faq">FAQ</a>
                <a href="../news.html">Outside docs</a>
            """,
        }

        self.assertEqual(
            self.extractor.get_link_sub_url_list(page),
            [
                "https://example.com/docs/",
                "https://example.com/docs/guide.html",
                "https://example.com/docs/api.html",
            ],
        )

    def test_relative_links_with_explicit_prefix(self):
        page = {
            "url": "https://example.com/docs/guide/index.html",
            "text": '<a href="../api.html">API</a><a href="/news.html">News</a>',
        }

        self.assertEqual(
            self.extractor.get_link_sub_url_list(page, target_url_prefix="https://example.com/docs/"),
            [page["url"], "https://example.com/docs/api.html"],
        )
