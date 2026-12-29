from fastapi import APIRouter

from woodstock.service_apis.data_structures.docker_models import ContainerState
from woodstock.service_apis.docker_api import DockerManager

router = APIRouter(prefix="/docker", tags=["Docker"])

manager = DockerManager()


@router.get("/containers")
async def get_containers() -> list[str]:
    return list(manager.containers.keys())


@router.get("/containers/info")
async def get_container_info(name: str) -> ContainerState:
    return manager.container_info(name)


@router.get("/containers/uptime")
async def get_container_uptime(name: str) -> ContainerState:
    return manager.container_info(name).uptime
