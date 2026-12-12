# Legacy combined account/name credential

Profile `sitla-account-id/1` and type `urn:sitla:credential:OperatorAccountIdentifierCredential:1` combine an immutable account URI, namespace, mandatory handle/handle URI, controller DID and bindingVersion. Its original subject schema and unsigned examples remain unchanged. It requires an accepted full VC securing/status adapter and namespace authority; neither a subject example nor its shape proves current control or uniqueness.

The split `sitla-account/1` and `sitla-account-handle/1` profiles were also historical designs. None of these account-URI or handle profiles is a current admission or issuance format. Current identity references use DIDs; see [CURRENT.md](../../../CURRENT.md) and [DID-only identity](../../../pages/protocol-identifiers.md).

Preserve historical schemas, examples and signed bytes unchanged for regression checks. Their validation under the original profile does not authorize current registration, login, migration, recovery or payout.
