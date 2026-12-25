"""Errors whose messages are safe to show to the model."""


class SecretsError(Exception):
    pass


class VaultError(SecretsError):
    pass


class DialogError(SecretsError):
    pass


class CommandError(SecretsError):
    pass
