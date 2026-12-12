import pytest


@pytest.mark.parametrize("path", ["/", "/register", "/login", "/terms", "/privacy"])
def test_page_renders(client, path):
    response = client.get(path)
    assert response.status_code == 200
    assert b"<html" in response.data.lower()


def test_terms_page_has_required_sections(client):
    html = client.get("/terms").data.decode()
    for heading in [
        "Acceptance of Terms",
        "Use of Service",
        "User Data",
        "Limitation of Liability",
        "Changes to Terms",
    ]:
        assert heading in html


def test_footer_links_to_terms(client):
    assert b'href="/terms"' in client.get("/").data


def test_privacy_page_has_required_sections(client):
    html = client.get("/privacy").data.decode()
    for heading in [
        "Data We Collect",
        "How We Use Your Data",
        "Data Storage",
        "Third Party Services",
        "Your Rights",
        "Changes to This Policy",
        "Contact Us",
    ]:
        assert heading in html


def test_footer_links_to_privacy(client):
    assert b'href="/privacy"' in client.get("/").data


@pytest.mark.parametrize(
    "path",
    ["/logout", "/profile", "/expenses/add", "/expenses/1/edit", "/expenses/1/delete"],
)
def test_placeholder_routes_respond(client, path):
    # Placeholder routes until their steps are implemented.
    assert client.get(path).status_code == 200


def test_unknown_route_404(client):
    assert client.get("/does-not-exist").status_code == 404


def test_expense_id_must_be_int(client):
    assert client.get("/expenses/abc/edit").status_code == 404
