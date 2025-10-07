from rest_framework.exceptions import APIException


class UnauthorizedError(APIException):
    status_code = 401
    default_detail = 'Unauthorized!'
    default_code = 'unauthorized'


class ConflictObjectError(APIException):
    status_code = 409
    default_detail = 'Conflict.'
    default_code = 'conflict'


class BadRequestError(APIException):
    status_code = 400
    default_detail = 'Bad Request.'
    default_code = 'bad_request'
