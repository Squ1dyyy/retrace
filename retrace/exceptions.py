"""Domain exceptions for Retrace."""


class RetraceError(Exception):
    """Base exception for all Retrace errors."""


class SessionNotFoundError(RetraceError):
    """Raised when a requested session does not exist in storage."""


class ExchangeNotFoundError(RetraceError):
    """Raised when a requested exchange does not exist in storage."""


class InvalidHarError(RetraceError):
    """Raised when a HAR file cannot be parsed or lacks required structure."""


class AnalysisError(RetraceError):
    """Raised when analysis cannot produce a valid client specification."""


class CodegenError(RetraceError):
    """Raised when code generation or post-processing fails."""


class ReplayError(RetraceError):
    """Raised when replay execution fails."""
