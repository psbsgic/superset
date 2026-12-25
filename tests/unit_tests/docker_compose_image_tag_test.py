
from pathlib import Path

import yaml


def test_image_tag_services_use_bundled_packages() -> None:
    repository_root = Path(__file__).resolve().parents[2]
    compose = yaml.safe_load(
        (repository_root / "docker-compose-image-tag.yml").read_text(),
    )
    image = compose["x-superset-image"]
    image_services = [
        service
        for service in compose["services"].values()
        if service.get("image") == image
    ]

    assert image_services
    assert all(
        service.get("environment", {}).get("DEV_MODE") == "false"
        for service in image_services
    )
    assert all(
        all(
            not isinstance(volume, str) or ":/app/superset-core" not in volume
            for volume in service.get("volumes", [])
        )
        for service in image_services
    )
