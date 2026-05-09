"""Metadata, Building_Metadata, and Global settings models."""

from __future__ import annotations

from pydantic import Field
from mbp_data.models.base import MBPBaseModel


class Metadata(MBPBaseModel):
    """Generation metadata wrapper."""

    generated_at: str | None = Field(default=None, alias="generatedAt")
    application: str | None = Field(default=None, alias="application")
    application_version: str | None = Field(default=None, alias="applicationVersion")
    schema_version: str | None = Field(default=None, alias="schemaVersion")


class Building_Metadata(MBPBaseModel):
    """Project-level metadata (Building_Metadata sheet, 19 fields).

    Identifies the project, designer, site, building usage, and design conditions.
    """

    project_name: str = Field(default="", alias="Project_Name")
    building_name: str = Field(default="", alias="Building_Name")
    project_code: str = Field(default="", alias="Project_Code")
    client_name: str = Field(default="", alias="Client_Name")
    architect_name: str = Field(default="", alias="Architect_Name")
    created_date: str = Field(default="", alias="Created_Date")
    modified_date: str = Field(default="", alias="Modified_Date")
    structure_type: str = Field(default="", alias="Structure_Type")
    stories_above: int = Field(default=0, alias="Stories_Above")
    stories_below: int = Field(default=0, alias="Stories_Below")
    building_use: str = Field(default="", alias="Building_Use")
    design_standard: str = Field(default="", alias="Design_Standard")
    seismic_zone: str = Field(default="", alias="Seismic_Zone")
    site_class: str = Field(default="", alias="Site_Class")
    seismic_system_x: str = Field(default="", alias="Seismic_System_X")
    seismic_system_y: str = Field(default="", alias="Seismic_System_Y")
    basic_wind_speed: float = Field(default=0.0, alias="Basic_Wind_Speed")
    terrain_category: str = Field(default="", alias="Terrain_Category")
    notes: str = Field(default="", alias="Notes")


class Global(MBPBaseModel):
    """Global project settings (units, origin, north direction)."""

    unit_system: str = Field(default="metric", alias="UnitSystem")
    origin_x: float = Field(default=0.0, alias="Origin_X")
    origin_y: float = Field(default=0.0, alias="Origin_Y")
    origin_z: float = Field(default=0.0, alias="Origin_Z")
    north_direction: str = Field(default="Y+", alias="North_Direction")
    true_north_angle: float = Field(default=0.0, alias="True_North_Angle")
