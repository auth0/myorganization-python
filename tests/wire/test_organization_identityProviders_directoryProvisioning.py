from .conftest import get_client, verify_request_count


def test_organization_identityProviders_directoryProvisioning_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organization.identity_providers.directory_provisioning.get.0"
    client = get_client(test_id)
    client.organization.identity_providers.directory_provisioning.get(
        idp_id="idp_id",
    )
    verify_request_count(test_id, "GET", "/identity-providers/idp_id/directory-provisioning", None, 1)


def test_organization_identityProviders_directoryProvisioning_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "organization.identity_providers.directory_provisioning.create.0"
    client = get_client(test_id)
    client.organization.identity_providers.directory_provisioning.create(
        idp_id="idp_id",
        request={"key": "value"},
    )
    verify_request_count(test_id, "POST", "/identity-providers/idp_id/directory-provisioning", None, 1)


def test_organization_identityProviders_directoryProvisioning_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organization.identity_providers.directory_provisioning.delete.0"
    client = get_client(test_id)
    client.organization.identity_providers.directory_provisioning.delete(
        idp_id="idp_id",
    )
    verify_request_count(test_id, "DELETE", "/identity-providers/idp_id/directory-provisioning", None, 1)


def test_organization_identityProviders_directoryProvisioning_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "organization.identity_providers.directory_provisioning.update.0"
    client = get_client(test_id)
    client.organization.identity_providers.directory_provisioning.update(
        idp_id="idp_id",
        synchronize_automatically=True,
    )
    verify_request_count(test_id, "PATCH", "/identity-providers/idp_id/directory-provisioning", None, 1)


def test_organization_identityProviders_directoryProvisioning_verify() -> None:
    """Test verify endpoint with WireMock"""
    test_id = "organization.identity_providers.directory_provisioning.verify.0"
    client = get_client(test_id)
    client.organization.identity_providers.directory_provisioning.verify(
        idp_id="idp_id",
        request={"key": "value"},
    )
    verify_request_count(test_id, "POST", "/identity-providers/idp_id/directory-provisioning/verify", None, 1)
