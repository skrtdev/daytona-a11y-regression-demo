from bs4 import BeautifulSoup

from app import app


def page():
    response = app.test_client().get("/")
    assert response.status_code == 200
    return BeautifulSoup(response.text, "html.parser")


def test_search_input_has_visible_label():
    soup = page()
    search = soup.find("input", {"type": "search"})

    assert search is not None
    assert soup.find("label", {"for": search["id"]}).get_text(strip=True)


def test_reset_button_has_accessible_name():
    soup = page()
    reset = soup.find("button", {"type": "reset"})

    assert reset is not None
    assert reset.get("aria-label") == "Reset filters"


def test_filter_status_is_polite_live_region():
    soup = page()
    status = soup.find(id="filter-status")

    assert status is not None
    assert status.get("role") == "status"
    assert status.get("aria-live") == "polite"


def test_filter_controls_are_grouped_with_pressed_state():
    soup = page()
    group = soup.find(attrs={"role": "group", "aria-label": "Issue state filters"})

    assert group is not None
    buttons = group.find_all("button")
    assert [button.get_text(strip=True) for button in buttons] == [
        "All",
        "Open",
        "Closed",
    ]
    assert [button.get("aria-pressed") for button in buttons] == [
        "true",
        "false",
        "false",
    ]
