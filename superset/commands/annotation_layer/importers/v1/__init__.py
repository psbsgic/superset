from typing import Any, Optional

from marshmallow import Schema

from superset.annotation_layers.schemas import ImportV1AnnotationLayerSchema
from superset.commands.annotation_layer.exceptions import AnnotationLayerImportError
from superset.commands.annotation_layer.importers.v1.utils import (
    import_annotation_layer,
)
from superset.commands.importers.v1 import ImportModelsCommand
from superset.daos.annotation_layer import AnnotationLayerDAO


class ImportAnnotationLayersCommand(ImportModelsCommand):
    """Import Annotation Layers"""

    dao = AnnotationLayerDAO
    model_name = "annotation_layer"
    prefix = "annotation_layers/"
    schemas: dict[str, Schema] = {
        "annotation_layers/": ImportV1AnnotationLayerSchema(),
    }
    import_error = AnnotationLayerImportError

    @staticmethod
    def _import(
        configs: dict[str, Any],
        overwrite: bool = False,
        contents: Optional[dict[str, Any]] = None,
    ) -> None:
        """
        Import annotation layer configs; pass overwrite to each import call;
        contents is accepted but not used.
        """

        for file_name, config in configs.items():
            if file_name.startswith("annotation_layers/"):
                import_annotation_layer(config, overwrite=overwrite)
