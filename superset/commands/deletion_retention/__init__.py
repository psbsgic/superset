"""Deletion retention: purge of soft-deleted entities.

Shared building blocks for the scheduled purge task
(``superset.tasks.deletion_retention``) and the operator force-purge
command, so the cascade cannot drift between the two surfaces.
"""
