from app import create_app


def make_app():
    app = create_app()
    app.config.update(
        TESTING=True,
        WTF_CSRF_ENABLED=False,
        SECRET_KEY='test-key',
    )
    return app


def test_public_pages_available():
    app = make_app()
    client = app.test_client()

    for route in ['/', '/about', '/pricing', '/contact']:
        response = client.get(route)
        assert response.status_code == 200


def test_subscribe_post_redirects_and_flash():
    app = make_app()
    client = app.test_client()

    response = client.post('/subscribe', data={'email': 'team@example.com'}, follow_redirects=True)
    assert response.status_code == 200
    assert 'успешно подписались'.encode('utf-8') in response.data
