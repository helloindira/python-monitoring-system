from fastapi import APIRouter, HTTPException, status
from app.schemas.metrics import MetricInput
from app.services import metric_service

router = APIRouter(prefix="/metrics", tags=["Metrics"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_metric(metric: MetricInput):
    """
    Create Metric API
    - Accepts metric details.
    - Validates the request using MetricInput schema.
    - Stores the metric using metric_service.
    - Returns the newly created metric.
    """
    return metric_service.create_metric(
        metric.model_dump()
    )

@router.get("/")
def get_metrics():
    """
    Get All Metrics API
    - Fetches all stored metrics.
    - Returns a list of metrics.
    """
    return metric_service.fetch_metrics()


@router.get("/{metric_id}")
def get_metric(metric_id: str):
    """
    Get Metric API
    - Accepts metric_id as a path parameter.
    - Searches for the metric.
    - Returns 404 if the metric does not exist.
    """
    result = metric_service.fetch_metric(metric_id)
    if not result:
        raise HTTPException(
            status_code=404,
            detail="Metric not found"
        )
    return result


@router.put("/{metric_id}")
def update_metric(metric_id: str, metric: MetricInput):
    """
    Update Metric API
    - Accepts metric_id and updated metric details.
    - Updates the existing metric.
    - Returns 404 if the metric does not exist.
    """
    result = metric_service.modify_metric(
        metric_id,
        metric.model_dump()
    )
    if not result:
        raise HTTPException(
            status_code=404,
            detail="Metric not found"
        )
    return result


@router.delete("/{metric_id}")
def delete_metric(metric_id: str):
    """
    Delete Metric API
    - Accepts metric_id.
    - Removes the metric from storage.
    - Returns 404 if the metric does not exist.
    """
    result = metric_service.remove_metric(metric_id)
    if not result:
        raise HTTPException(
            status_code=404,
            detail="Metric not found"
        )
    return {"message": "Metric deleted successfully"}