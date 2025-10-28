from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- Selektor Menu (Tetap) ---
USER_MENU_TOGGLE_ID = "action-menu-toggle-0"

# --- Selektor Grades (Diubah) ---
# Diambil dari HTML: <a ... aria-labelledby="actionmenuaction-2"> ... <span>Grades</span>
GRADES_LINK_XPATH = "//a[@aria-labelledby='actionmenuaction-2']"

# Diambil dari HTML: <a href=".../grade/report/overview/index.php" ...>
GRADES_PAGE_URL_FRAGMENT = "/grade/report/overview/index.php"

# Diambil dari HTML: <div class="page-header-headings"><h1>...</h1></div>
# Selektor ini SAMA dengan halaman Kalender, yang mana itu bagus.
PAGE_HEADING_SELECTOR = (By.XPATH, "//div[@class='page-header-headings']/h1")


@when('The Student clicks their name in the "User Menu" to view grades')
def step_impl(context):
    """Mengklik tombol menu pengguna (toggle) untuk membuka dropdown."""
    try:
        user_menu_toggle = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "action-menu-toggle-0"))
        )
        user_menu_toggle.click()
    except Exception as e:
        raise AssertionError(f"Gagal menemukan atau mengklik user menu toggle (ID: action-menu-toggle-0). Error: {e}")


@when('The Student clicks the "Grades" option from the dropdown menu')
def step_impl(context):
    """Mengklik link 'Grades' di dalam dropdown yang sudah terbuka."""
    try:
        grades_link = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, GRADES_LINK_XPATH))
        )
        grades_link.click()
    except Exception as e:
        raise AssertionError(f"Gagal menemukan atau mengklik link 'Grades' (XPATH: {GRADES_LINK_XPATH}). Error: {e}")


@then('The Student should be redirected to the "Grades" page')
def step_impl(context):
    """Memverifikasi bahwa URL telah berubah ke halaman Grades."""
    try:
        WebDriverWait(context.driver, 15).until(
            EC.url_contains(GRADES_PAGE_URL_FRAGMENT)
        )
        current_url = context.driver.current_url
        assert GRADES_PAGE_URL_FRAGMENT in current_url, \
            f"Tidak dialihkan ke halaman Grades. URL Saat Ini: {current_url}"

    except Exception as e:
        raise AssertionError(f"Timeout menunggu pengalihan ke halaman Grades. Error: {e}")


@then('The Student should see the header containing their name "{user_name}"')
def step_impl(context, user_name):
    """Memverifikasi bahwa header H1 di halaman baru berisi nama pengguna."""
    try:
        # Menunggu header H1 untuk memuat dan berisi teks nama pengguna
        WebDriverWait(context.driver, 10).until(
            EC.text_to_be_present_in_element(PAGE_HEADING_SELECTOR, user_name)
        )
        heading_text = context.driver.find_element(*PAGE_HEADING_SELECTOR).text
        assert user_name in heading_text, f"Header tidak menunjukkan '{user_name}'. Ditemukan: {heading_text}"

        print(f"Navigasi ke halaman 'Grades' (Overview) untuk {user_name} berhasil diverifikasi.")

    except Exception as e:
        raise AssertionError(
            f"Gagal menemukan judul halaman '{user_name}' (Selektor: {PAGE_HEADING_SELECTOR}). Error: {e}")