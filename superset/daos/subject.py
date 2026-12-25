
from superset.daos.base import BaseDAO
from superset.subjects.models import Subject


class SubjectDAO(BaseDAO[Subject]):
    """DAO for the Subject model.

    Subjects are derived from Users, Roles, and Groups (kept in sync via hooks),
    so this DAO only needs the read/create/delete operations inherited from
    ``BaseDAO``.
    """
