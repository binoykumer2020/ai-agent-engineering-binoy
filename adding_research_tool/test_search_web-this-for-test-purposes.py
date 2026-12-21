import unittest
from unittest.mock import Mock, patch

import requests

from tools import search_web


class SearchWebTests(unittest.TestCase):
    @patch.dict("os.environ", {"SERPAPI_API_KEY": "test-key"})
    @patch("tools.requests.get")
    def test_maps_google_results_and_limits_count(self, get):
        get.return_value = Mock(
            status_code=200,
            json=Mock(return_value={
                "search_metadata": {"status": "Success"},
                "organic_results": [
                    {"title": "First", "link": "https://example.com/1", "snippet": "Text"},
                    {"title": "Second", "link": "https://example.com/2"},
                ],
            }),
        )

        self.assertEqual(
            search_web("AI jobs", max_results="1"),
            [{"title": "First", "url": "https://example.com/1", "snippet": "Text"}],
        )
        self.assertEqual(get.call_args.kwargs["params"]["num"], 1)

    @patch.dict("os.environ", {"SERPAPI_API_KEY": "test-key"})
    @patch("tools.requests.get")
    def test_empty_success_is_not_an_error(self, get):
        get.return_value = Mock(
            status_code=200,
            json=Mock(return_value={
                "search_metadata": {"status": "Success"},
                "error": "Google hasn't returned any results for this query.",
            }),
        )
        self.assertEqual(search_web("no results"), [])

    @patch.dict("os.environ", {}, clear=True)
    @patch("tools.requests.get")
    def test_missing_api_key_fails_before_request(self, get):
        with self.assertRaisesRegex(RuntimeError, "SERPAPI_API_KEY"):
            search_web("AI jobs")
        get.assert_not_called()

    @patch.dict("os.environ", {"SERPAPI_API_KEY": "test-key"})
    @patch("tools.requests.get")
    def test_unsuccessful_search_status_is_reported(self, get):
        get.return_value = Mock(
            status_code=200,
            json=Mock(return_value={"search_metadata": {"status": "Error"}}),
        )
        with self.assertRaisesRegex(RuntimeError, "status: Error"):
            search_web("AI jobs")

    @patch.dict("os.environ", {"SERPAPI_API_KEY": "test-key"})
    @patch("tools.requests.get")
    def test_api_errors_do_not_expose_key(self, get):
        get.return_value = Mock(status_code=429)
        with self.assertRaisesRegex(RuntimeError, "HTTP 429") as error:
            search_web("AI jobs")
        self.assertNotIn("test-key", str(error.exception))

        get.side_effect = requests.Timeout("https://serpapi.com/search?api_key=test-key")
        with self.assertRaisesRegex(RuntimeError, "Timeout") as error:
            search_web("AI jobs")
        self.assertNotIn("test-key", str(error.exception))


if __name__ == "__main__":
    unittest.main()
