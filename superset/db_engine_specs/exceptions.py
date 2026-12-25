from superset.exceptions import SupersetException


class SupersetDBAPIError(SupersetException):
    pass


class SupersetDBAPIDataError(SupersetDBAPIError):
    pass


class SupersetDBAPIDatabaseError(SupersetDBAPIError):
    pass


class SupersetDBAPIConnectionError(SupersetDBAPIError):
    pass


class SupersetDBAPIOperationalError(SupersetDBAPIError):
    pass


class SupersetDBAPIProgrammingError(SupersetDBAPIError):
    status = 400
