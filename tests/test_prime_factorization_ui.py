from __future__ import annotations

import unittest

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


class PrimeFactorizationUITest(unittest.TestCase):
    """Simple UI test for prime factorization feature."""

    BASE_URL = "http://www.atoolbox.net/xxx"
    INPUT_ID = "factor-input"
    SUBMIT_ID = "factor-submit-btn"
    RESULT_ID = "factor-result"

    def setUp(self) -> None:
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,720")
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, timeout=8)

    def tearDown(self) -> None:
        self.driver.quit()

    @staticmethod
    def _normalize_result(text: str) -> str:
        cleaned = text.strip().replace(" ", "")
        return cleaned.replace("×", "x").replace("*", "x")

    def test_factorize_100_should_include_2x2x5x5(self) -> None:
        """Input 100 and verify expected factorization result."""
        self.driver.get(self.BASE_URL)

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
