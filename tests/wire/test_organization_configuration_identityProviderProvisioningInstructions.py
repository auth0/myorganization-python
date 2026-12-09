from .conftest import get_client, verify_request_count


def test_organization_configuration_identityProviderProvisioningInstructions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organization.configuration.identity_provider_provisioning_instructions.get.0"
    client = get_client(test_id)
    client.organization.configuration.identity_provider_provisioning_instructions.get(
        strategy="adfs",
        locale="en",
    )
    verify_request_count(
        test_id, "GET", "/config/identity-provider-provisioning-instructions/adfs", {"locale": "en"}, 1
    )
