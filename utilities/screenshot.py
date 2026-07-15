import os
from datetime import datetime


def capture_screenshot(driver, test_name):

    folder = "screenshots"

    os.makedirs(folder, exist_ok=True)

    filename = f"{test_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

    path = os.path.join(folder, filename)

    driver.save_screenshot(path)

    print(f"Screenshot saved: {path}")

    return path