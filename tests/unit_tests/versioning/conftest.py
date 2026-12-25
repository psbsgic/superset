"""Shared disposable database fixture for native version capture tests."""

from collections.abc import Iterator

import pytest
from flask_appbuilder import Model
from sqlalchemy.orm import Session

from superset.app import SupersetApp
from superset.extensions import db


@pytest.fixture
def capture_session(app: SupersetApp) -> Iterator[Session]:
    """Create only disposable in-memory tables; retain native listener wiring."""
    assert db.engine.url.get_backend_name() == "sqlite"
    assert not db.engine.url.database
    Model.metadata.create_all(db.engine)
    session: Session = db.session()
    yield session
    db.session.remove()
    Model.metadata.drop_all(db.engine)
