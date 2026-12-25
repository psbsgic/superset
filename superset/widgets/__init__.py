"""
Schema-driven controls for Dashboard V2 widgets (experimental).

Each data-backed widget type declares its control panel as a Pydantic
model whose JSON Schema *is* the control panel. That single backend-owned schema
drives both the human control panel (rendered generically with JSONForms in the
dashboard Inspector) and read-only MCP progressive disclosure, so an agent and a
human edit the same ``node.props`` by different routes.

This reuses the Semantic Layer's schema machinery verbatim
(``superset_core.semantic_layers.config.build_configuration_schema`` /
``check_dependencies``) and the ``x-control`` / ``x-dynamic`` / ``x-dependsOn`` /
``x-propertyOrder`` conventions.

See ``WIDGET_FRAMEWORK.md`` for the broader proposal. This POC implements only
the control-schema half of that contract; widget data is still fetched on the
frontend via the v1 ``/api/v1/chart/data`` path. In the eventual design this
package lives in ``superset-core``; it is kept in the app here to move quickly.
"""
