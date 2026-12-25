"""Immutable archive-time dashboard membership, registered on shared metadata."""

import sqlalchemy as sa
from flask_appbuilder import Model
from sqlalchemy_utils import UUIDType

version_chart_archive_scope_table = sa.Table(
    "version_chart_archive_scope",
    Model.metadata,  # pylint: disable=no-member
    sa.Column("id", UUIDType(binary=True), primary_key=True),
    # The migration owns the FK to Continuum's dynamically registered table.
    sa.Column("transaction_id", sa.BigInteger, nullable=False),
    sa.Column("chart_id", sa.Integer, nullable=False),
    sa.Column("chart_uuid", UUIDType(binary=True), nullable=False),
    sa.Column("dashboard_id", sa.Integer, nullable=False),
    sa.Column("dashboard_uuid", UUIDType(binary=True), nullable=False),
    sa.UniqueConstraint(
        "transaction_id",
        "chart_uuid",
        "dashboard_id",
        "dashboard_uuid",
        name="uq_chart_archive_scope_identity",
    ),
    sa.Index(
        "ix_chart_archive_scope_dashboard",
        "dashboard_id",
        "dashboard_uuid",
        "transaction_id",
    ),
    sa.Index("ix_chart_archive_scope_chart", "chart_id", "transaction_id"),
    extend_existing=True,
)
