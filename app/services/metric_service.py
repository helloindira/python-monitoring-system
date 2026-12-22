from app.repo import metrics_repo


def create_metric(data):
    """
    Create a new monitoring metric.
    Returns:
        dict: Newly created metric.
    Description:
        Passes metric data to the repository layer
        for saving in the database or storage.
    """
    return metrics_repo.save_metric(data)


def fetch_metrics():
    """
    Retrieve all monitoring metrics.
    Returns:
        list: List of all available metrics.
    Description:
        Calls the repository layer to fetch
        all stored monitoring metrics.
    """
    return metrics_repo.get_all_metrics()


def fetch_metric(metric_id):
    """
    Retrieve a specific metric using its ID.
    Returns:
        dict or None: Metric details if found,otherwise None.
    Description:
        Fetches a particular metric from
        the repository layer.
    """
    return metrics_repo.get_metric(metric_id)


def modify_metric(metric_id, data):
    """
    Update an existing monitoring metric.
    Returns:
        dict or None: Updated metric if found,
                      otherwise None.
    Description:
        Passes the metric ID and updated data
        to the repository layer.
    """
    return metrics_repo.update_metric(
        metric_id, data
    )

def remove_metric(metric_id):
    """
    Delete a monitoring metric.
    Returns:
        bool: True if deleted, False if not found.
    Description:
        Requests the repository layer to delete
        the specified metric.
    """
    return metrics_repo.delete_metric(metric_id)