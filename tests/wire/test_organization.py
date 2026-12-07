from .conftest import get_client, verify_request_count


def test_organization_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organization.delete.0"
    client = get_client(test_id)
    client.organization.delete()
    verify_request_count(test_id, "DELETE", "/", None, 1)
