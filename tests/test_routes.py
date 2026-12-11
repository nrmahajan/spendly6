import pytest


@pytest.mark.parametrize("path", ["/", "/register", "/login"])
def test_page_renders(client, path):
    response = client.get(path)
    assert response.status_code == 200
    assert b"<html" in response.data.lower()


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
