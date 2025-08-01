import os
from playwright.sync_api import sync_playwright

st.title("Website Screenshot App")

url = st.text_input("Enter a URL", key="url")
url_node = nm.useState()
url_node.v = url

if url:
    screenshot_path = "screenshot"

    if not '://' in url:
        url = 'http://' + url

    try:
        os.makedirs("static", exist_ok=True)

        h1_text = nm.useState()
        img = nm.useState()

        if url_node.changed:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                page = browser.new_page()
                page.goto(url, timeout=10000)

                # Try h1 first, fall back to title
                try:
                    h1_text.v = page.locator("h1").first.inner_text(timeout=3000)
                    if not h1_text.v.strip():
                        raise Exception("Empty <h1>")
                except Exception:
                    h1_text.v = page.title()
                st.page_title=page.title()
                img.v = page.screenshot(full_page=True)
                browser.close()

        st.save_image(screenshot_path,img.v)
        st.write(f"Screenshot for {url}:<br><img src='/screenshot/{screenshot_path}' width='600'>")
        st.write(f"Header: {h1_text.v}")

    except Exception as e:
        st.write(f"Error: {e}")
