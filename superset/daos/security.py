
from typing import Optional

from superset.connectors.sqla.models import RowLevelSecurityFilter
from superset.daos.base import BaseDAO
from superset.extensions import db


class RLSDAO(BaseDAO[RowLevelSecurityFilter]):
    @classmethod
    def validate_uniqueness(cls, name: str, rule_id: Optional[int] = None) -> bool:
        """
        Validate that the RLS rule name is unique.

        :param name: RLS rule name
        :param rule_id: id of the rule being updated, excluded from the check so
            that saving a rule without renaming it is not treated as a collision
        :return: True if the name is unique, False otherwise
        """
        query = db.session.query(RowLevelSecurityFilter).filter(
            RowLevelSecurityFilter.name == name
        )
        if rule_id is not None:
            query = query.filter(RowLevelSecurityFilter.id != rule_id)
        return not db.session.query(query.exists()).scalar()
