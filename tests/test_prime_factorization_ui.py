from __future__ import annotations

import unittest
from urllib.parse import quote

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


class PrimeFactorizationUITest(unittest.TestCase):
    """Simple UI test for prime factorization feature with local mock page."""

    INPUT_ID = "factor-input"
    SUBMIT_ID = "factor-submit-btn"
    RESULT_ID = "factor-result"
    MOCK_FACTORIZATION = {
        "100": "2 x 2 x 5 x 5",
        "84": "2 x 2 x 3 x 7",
        "97": "97",
    }

    def setUp(self) -> None:
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,720")
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, timeout=8)
        self.base_url = self._build_mock_page_url()

    def tearDown(self) -> None:
        self.driver.quit()

    @staticmethod
    def _normalize_result(text: str) -> str:
        cleaned = text.strip().replace(" ", "")
        return cleaned.replace("×", "x").replace("*", "x")

    @classmethod
    def _build_mock_page_url(cls) -> str:
        mock_js_obj = ", ".join(
            f'"{number}": "{result}"' for number, result in cls.MOCK_FACTORIZATION.items()
        )
        html = f"""
<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><title>Mock Prime Factorization</title></head>
<body>
  <h1>分解质因数（Mock）</h1>
  <input id="{cls.INPUT_ID}" type="text" />
  <button id="{cls.SUBMIT_ID}" type="button">计算</button>
  <div id="{cls.RESULT_ID}"></div>
  <script>
    const mockData = {{{mock_js_obj}}};
    document.getElementById("{cls.SUBMIT_ID}").addEventListener("click", function () {{
      const value = document.getElementById("{cls.INPUT_ID}").value.trim();
      const result = mockData[value] || "未命中Mock数据";
      document.getElementById("{cls.RESULT_ID}").textContent = result;
    }});
  </script>
</body>
</html>
"""
        return "data:text/html;charset=utf-8," + quote(html)

    def test_factorize_100_should_include_2x2x5x5(self) -> None:
        """Input 100 on mock page and verify expected factorization result."""
        self.driver.get(self.base_url)

        number_input = self.wait.until(
            ec.presence_of_element_located((By.ID, self.INPUT_ID))
        )
        calc_btn = self.wait.until(ec.element_to_be_clickable((By.ID, self.SUBMIT_ID)))

        number_input.clear()
        number_input.send_keys("100")
        calc_btn.click()

        try:
            result_box = self.wait.until(
                ec.visibility_of_element_located((By.ID, self.RESULT_ID))
            )
        except TimeoutException as exc:
            self.fail(f"Result element not visible in time: {exc}")

        normalized = self._normalize_result(result_box.text)
        self.assertIn("2x2x5x5", normalized)


if __name__ == "__main__":
    unittest.main(verbosity=2)
