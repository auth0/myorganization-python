from .conftest import get_client, verify_request_count


def test_organization_identityProviders_tests_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "organization.identity_providers.tests.create.0"
    client = get_client(test_id)
    client.organization.identity_providers.tests.create(
        idp_id="idp_id",
        request={"key": "value"},
    )
    verify_request_count(test_id, "POST", "/identity-providers/idp_id/tests", None, 1)


def test_organization_identityProviders_tests_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organization.identity_providers.tests.get.0"
    client = get_client(test_id)
    client.organization.identity_providers.tests.get(
        idp_id="idp_id",
        test_id="test_id",
    )
    verify_request_count(test_id, "GET", "/identity-providers/idp_id/tests/test_id", None, 1)
