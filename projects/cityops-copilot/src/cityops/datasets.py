from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DatasetSpec:
    dataset_id: str
    time_col: str
    lat_col: str
    lon_col: str
    category_col: str


DATASETS: dict[str, DatasetSpec] = {
    "sf311": DatasetSpec(
        dataset_id="vw6y-z8j6",
        time_col="requested_datetime",
        lat_col="lat",
        lon_col="long",
        category_col="service_name",
    ),
    "sfpd": DatasetSpec(
        dataset_id="wg3w-h783",
        time_col="incident_datetime",
        lat_col="latitude",
        lon_col="longitude",
        category_col="incident_category",
    ),
    "fire_ems": DatasetSpec(
        dataset_id="nuek-vuh3",
        # Timestamp + geo in this dataset:
        # - time: received_dttm (datetime)
        # - location: case_location is GeoJSON Point with coordinates [lon, lat]
        time_col="received_dttm",
        lat_col="__lat_from_case_location__",
        lon_col="__lon_from_case_location__",
        category_col="call_type",
    ),
}

