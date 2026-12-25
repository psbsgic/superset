from flask_babel import lazy_gettext as _

from superset.commands.exceptions import (
    CommandException,
    CommandInvalidError,
    CreateFailedError,
    DeleteFailedError,
    ImportFailedError,
    ValidationError,
)


class AnnotationLayerInvalidError(CommandInvalidError):
    message = _("Annotation layer parameters are invalid.")


class AnnotationLayerCreateFailedError(CreateFailedError):
    message = _("Annotation layer could not be created.")


class AnnotationLayerUpdateFailedError(CreateFailedError):
    message = _("Annotation layer could not be updated.")


class AnnotationLayerNotFoundError(CommandException):
    message = _("Annotation layer not found.")


class AnnotationLayerDeleteFailedError(DeleteFailedError):
    message = _("Annotation layers could not be deleted.")


class AnnotationLayerDeleteIntegrityError(CommandException):
    message = _("Annotation layer has associated annotations.")


class AnnotationLayerImportError(ImportFailedError):
    message = _("Import annotation layer failed for an unknown reason")


class AnnotationLayerNameUniquenessValidationError(ValidationError):
    """
    Marshmallow validation error for annotation layer name already exists
    """

    def __init__(self) -> None:
        super().__init__([_("Name must be unique")], field_name="name")
