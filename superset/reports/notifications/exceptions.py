from superset.exceptions import SupersetException


class NotificationError(SupersetException):
    """
    Generic unknown exception - only used when
    bubbling up unknown exceptions from lower levels
    """


class NotificationTransientError(NotificationError):
    """Temporary third-party delivery failure surfaced as a report system error."""


class SlackV1NotificationError(SupersetException):
    """
    Report should not be run with the slack v1 api
    """

    message = """Report should not be run with the Slack V1 api.
    Attempting to run with V2 if required Slack scopes are available"""

    status = 422


class NotificationParamException(SupersetException):
    status = 422


class NotificationAuthorizationException(SupersetException):
    status = 401


class NotificationUnprocessableException(SupersetException):
    """
    When a third party client service is down.
    The request should be retried. There is no further
    action required on our part or the user's other than to retry
    """

    status = 400


class NotificationMalformedException(SupersetException):
    status = 400
