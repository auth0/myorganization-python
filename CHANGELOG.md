# Change Log

## [2.1.0](https://github.com/auth0/myorganization-python/tree/2.1.0) (2026-12-09)
[Full Changelog](https://github.com/auth0/myorganization-python/compare/2.0.0...2.1.0)

**Breaking Changes**
- `OrganizationDetails.delete` moved to `Organization.delete`. Replace `client.organization_details.delete()` with `client.organization.delete()` (including the async and `with_raw_response` variants). The old method is removed with no deprecated alias [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- `id` and `access_level` removed from the request types `IdpAdfsRequest`, `IdpGoogleAppsRequest`, `IdpOidcRequest`, `IdpOktaRequest`, `IdpPingFederateRequest`, `IdpSamlpRequest`, and `IdpWaadRequest`. Both fields are read-only, so stop passing them [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))

**Added**
- Directory provisioning - `client.organization.identity_providers.directory_provisioning` with `get`, `create`, `update`, `delete`, and `verify` [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- Identity provider tests - `client.organization.identity_providers.tests` with `create` and `get`, plus the `IdpTest*` response types [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- Identity provider instructions - `client.organization.configuration.identity_provider_instructions.get` and `identity_provider_provisioning_instructions.get`, plus the `IdpInstructions*` and `IdpProvisioningInstructions*` types [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- Domain updates - `client.organization.domains.update` for `use_for_organization_discovery`, with `UpdateOrganizationDomainResponseContent` [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- SCIM tokens - `client.organization.identity_providers.provisioning.scim_tokens.get` [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- Deletion behavior - `OrganizationDeletionBehaviorEnum` (`allow`, `allow_if_empty`) [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- Identity provider config - `IdentityProvidersConfigUserAttributes`, `IdentityProvidersConfigDomainAliases`, and a `google_workspace` provisioning option [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- New OAuth scopes for identity provider tests, groups, and group roles (`OAuthScope`) [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))

**Changed**
- `GetConfigurationResponseContent` gains `organization_deletion_behavior` and `use_for_organization_discovery` [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- `OrgDomain` gains `use_for_organization_discovery` and `identity_provider_association` [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- `domains.create` gains an optional `use_for_organization_discovery` parameter [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- `scim_tokens.create`: omitting `token_lifetime` now applies the connection profile's default or maximum expiry, where it previously meant a non-expiring token. Pass `token_lifetime=None` for a non-expiring token, which is rejected if the connection profile sets a maximum allowed expiry [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- `scim_tokens.create` gains an optional `scopes` parameter [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- `IdentityProvidersConfigStrategyBase` gains an optional `user_attributes` [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))
- `IdentityProvidersConfig` gains a required `domain_aliases_config` and is the response of `configuration.identity_providers.get` [\#43](https://github.com/auth0/myorganization-python/pull/43) ([fern-api](https://github.com/apps/fern-api))

## [2.0.0](https://github.com/auth0/myorganization-python/tree/2.0.0) (2026-09-17)
[Full Changelog](https://github.com/auth0/myorganization-python/compare/1.0.0...2.0.0)

This is a major version change that contains breaking changes. Please review carefully before migrating.

**Breaking Changes**
- Removed `Automatic`, `Manual`, and `FedMetadataXml` from the package root exports [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- `domains.identity_providers.get` renamed to `list` [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- `invitations.delete` resignatured to batch shape [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- `members.get` returns `OrgMemberBase` with no `roles`. Fetch roles via `members.roles.list` [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- SAML IdP: `cert` renamed to `signing_cert`, and additional fields are now required [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- ADFS IdP: `fed_metadata_xml` is now required [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))

**Added**
- User Stores - `client.organization.user_stores.list` with corresponding response types [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- Invitation Roles - `client.organization.invitations.roles.list` (`GET member-invitations/{id}/roles`) [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- Delete Organization - `client.organization_details.delete()` (`DELETE /organizations/{id}`) [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- Cross-App Access - `CrossAppAccessResourceApp` and related config/status types [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- Third-party client access - `OrgThirdPartyClientAccessConfig` and related types [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- SCIM provisioning on identity providers - `IdentityProvidersConfigProvisioningConfiguration` and related types [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- Member access levels - `OrganizationMemberAccessLevelEnum` (`none`, `readonly`, `limited`, `full`) [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- New OAuth scopes for all added surfaces (`OAuthScope`) [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))

**Changed**
- `identity_providers.list()` gains filter params and raises `BadRequestError` on HTTP 400 [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- Pagination: `include_totals` request param added, plus `total` and `total_is_capped` on paginated responses [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- `user_store_id` added to `MemberInvitation` [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- SAML IdP gains `discovery_url`, and `options` / `attributes` optionality is adjusted [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))
- `members.roles.unassign` now calls `POST .../unassign-roles` [\#41](https://github.com/auth0/myorganization-python/pull/41) ([fern-api](https://github.com/apps/fern-api))

## [1.0.0](https://github.com/auth0/myorganization-python/tree/1.0.0) (2026-06-16)

`v1.0.0` is the first stable release of the **Auth0 My Organization Python SDK** — a Fern-generated SDK for the Auth0 My Organization API. The API surface is now stable.

**Added**
- `MyOrganizationClient` and `AsyncMyOrganizationClient` high-level wrappers with domain-based URL derivation
- `TokenProvider` and `AsyncTokenProvider` for automatic OAuth 2.0 client credentials token management with caching and auto-refresh
- Organization Details API — get and update org display name and branding
- Organization Domains API — list, create, get, delete, and verify custom domains with cursor-based pagination
- Organization Identity Providers API — create, get, list, update, delete, and detach IDPs; refresh attribute mappings
- Organization Members API — list and get organization members [\#13](https://github.com/auth0/myorganization-python/pull/13)
- Organization Member Roles API — list, assign, and unassign roles for a member [\#13](https://github.com/auth0/myorganization-python/pull/13)
- Organization Memberships API — remove members from the organization [\#13](https://github.com/auth0/myorganization-python/pull/13)
- Organization Roles API — list roles available in the organization [\#13](https://github.com/auth0/myorganization-python/pull/13)
- Organization Member Invitations API — list, create, get, and delete invitations [\#13](https://github.com/auth0/myorganization-python/pull/13)
- Provisioning API — create, get, delete provisioning configs; refresh provisioning attribute mappings
- SCIM Tokens API — list, create, and revoke SCIM tokens per IDP
- Configuration API — retrieve API configuration
- Raw HTTP response access via `.with_raw_response` for status codes, headers, and response data
- Automatic retries with exponential backoff on 408, 429, and 5XX responses
- Configurable timeouts, retries, and custom headers at client and per-request level

**Changed**
- Dropped support for Python 3.9; the minimum supported version is now Python 3.10 [\#13](https://github.com/auth0/myorganization-python/pull/13)

### Installation

```sh
poetry add myorganization-python==1.0.0
```

### Requirements
- Python >= 3.10

## [1.0.0b0](https://github.com/auth0/myorganization-python/tree/1.0.0b0) (2026-04-09)

`v1.0.0b0` is the first release of the **Auth0 My Organization Python SDK** — a Fern-generated SDK for the Auth0 My Organization API.

**Added**
- `MyOrganizationClient` and `AsyncMyOrganizationClient` high-level wrappers with domain-based URL derivation [\#4](https://github.com/auth0/myorganization-python/pull/4)
- `TokenProvider` and `AsyncTokenProvider` for automatic OAuth 2.0 client credentials token management with caching and auto-refresh [\#4](https://github.com/auth0/myorganization-python/pull/4)
- Organization Details API — get and update org display name and branding [\#4](https://github.com/auth0/myorganization-python/pull/4)
- Organization Domains API — list, create, get, delete, and verify custom domains with cursor-based pagination [\#4](https://github.com/auth0/myorganization-python/pull/4)
- Organization Identity Providers API — create, get, list, update, delete, and detach IDPs; refresh attribute mappings [\#4](https://github.com/auth0/myorganization-python/pull/4)
- Provisioning API — create, get, delete provisioning configs; refresh provisioning attribute mappings [\#4](https://github.com/auth0/myorganization-python/pull/4)
- SCIM Tokens API — list, create, and revoke SCIM tokens per IDP [\#4](https://github.com/auth0/myorganization-python/pull/4)
- Configuration API — retrieve API configuration [\#4](https://github.com/auth0/myorganization-python/pull/4)
- Raw HTTP response access via `.with_raw_response` for status codes, headers, and response data [\#4](https://github.com/auth0/myorganization-python/pull/4)
- Automatic retries with exponential backoff on 408, 429, and 5XX responses [\#4](https://github.com/auth0/myorganization-python/pull/4)
- `Auth0-Client` telemetry header on every request [\#4](https://github.com/auth0/myorganization-python/pull/4)
- Configurable timeouts, retries, and custom headers at client and per-request level [\#4](https://github.com/auth0/myorganization-python/pull/4)

**Fixed**
- Use `AsyncTokenProvider` in async client to prevent event loop blocking [\#4](https://github.com/auth0/myorganization-python/pull/4)

### Installation

```sh
poetry add myorganization-python==1.0.0b0
```

### Requirements
- Python >= 3.9
