"""Grid line and Level models."""

from __future__ import annotations

from pydantic import Field
from mbp_data.models.base import MBPBaseModel


class GridLine(MBPBaseModel):
    """A single grid line (通り芯) on either X or Y axis."""

    axis: str = Field(default="X", alias="Axis")
    label: str = Field(default="", alias="Label")
    span: float = Field(default=0.0, alias="Span")
    distance: float = Field(default=0.0, alias="Distance")  # Computed cumulative


class Level(MBPBaseModel):
    """A floor level (階) of the building."""

    name: str = Field(default="", alias="Name")
    label: str = Field(default="", alias="Label")
    height: float = Field(default=0.0, alias="Height")
    distance: float = Field(default=0.0, alias="Distance")  # Computed cumulative
    top_of_beam_offset: float = Field(default=0.0, alias="Top_of_Beam_Offset")
    sl_offset: float = Field(default=0.0, alias="SL_Offset")
