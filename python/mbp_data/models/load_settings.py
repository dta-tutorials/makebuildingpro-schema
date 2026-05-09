"""Load setting models (v5.0+).

5 load setting types:
- LoadSetting (legacy v4 backward compat)
- LoadSettingJPN (Japan Building Standards Act §85 compliant)
- LoadSettingINT (international: ASCE/Eurocode style)
- SnowLoadSetting
- LoadCombinationSetting
"""

from __future__ import annotations

from pydantic import Field
from mbp_data.models.base import MBPBaseModel


class LoadSetting(MBPBaseModel):
    """Legacy (v4) load setting. Preserved for backward compatibility.

    JPN/INT specific load settings are preferred in v5.0+.
    """

    load_id: str = Field(default="", alias="Load_ID")
    room_name: str = Field(default="", alias="Room_Name")
    dl: float = Field(default=0.0, alias="DL")
    ll_floor: float = Field(default=0.0, alias="LL_Floor")
    ll_frame: float = Field(default=0.0, alias="LL_Frame")
    ll_seismic: float = Field(default=0.0, alias="LL_Seismic")
    notes: str = Field(default="", alias="Notes")


class LoadSettingJPN(MBPBaseModel):
    """Japan Building Standards Act §85 compliant load setting (v5.0)."""

    load_id: str = Field(default="", alias="Load_ID")
    room_name: str = Field(default="", alias="Room_Name")
    dl: float = Field(default=0.0, alias="DL")
    ll_floor: float = Field(default=0.0, alias="LL_Floor")
    ll_frame: float = Field(default=0.0, alias="LL_Frame")
    ll_seismic: float = Field(default=0.0, alias="LL_Seismic")
    is_roof: bool = Field(default=False, alias="Is_Roof")
    snow_zone_id: str = Field(default="", alias="Snow_Zone_ID")
    notes: str = Field(default="", alias="Notes")


class LoadSettingINT(MBPBaseModel):
    """International (ASCE/Eurocode) load setting (v5.0)."""

    load_id: str = Field(default="", alias="Load_ID")
    description: str = Field(default="", alias="Description")
    dl: float = Field(default=0.0, alias="DL")
    sdl: float = Field(default=0.0, alias="SDL")
    ll: float = Field(default=0.0, alias="LL")
    load_case_dl: str = Field(default="", alias="Load_Case_DL")
    load_case_sdl: str = Field(default="", alias="Load_Case_SDL")
    load_case_ll: str = Field(default="", alias="Load_Case_LL")
    is_roof: bool = Field(default=False, alias="Is_Roof")
    snow_zone_id: str = Field(default="", alias="Snow_Zone_ID")
    notes: str = Field(default="", alias="Notes")


class SnowLoadSetting(MBPBaseModel):
    """Snow load setting (v5.0)."""

    zone_id: str = Field(default="", alias="Zone_ID")
    description: str = Field(default="", alias="Description")
    ground_depth_cm: float = Field(default=0.0, alias="Ground_Depth_cm")
    unit_load: float = Field(default=0.0, alias="Unit_Load")
    reduction_factor: float = Field(default=1.0, alias="Reduction_Factor")
    snow_load_kpa: float = Field(default=0.0, alias="Snow_Load_kPa")
    ground_load_kpa: float = Field(default=0.0, alias="Ground_Load_kPa")
    load_case_name: str = Field(default="", alias="Load_Case_Name")
    notes: str = Field(default="", alias="Notes")


class LoadCombinationSetting(MBPBaseModel):
    """Load combination setting (v5.0)."""

    combo_id: str = Field(default="", alias="Combo_ID")
    name: str = Field(default="", alias="Name")
    combo_type: str = Field(default="Linear Add", alias="Combo_Type")
    case_name: str = Field(default="", alias="Case_Name")
    factor: float = Field(default=1.0, alias="Factor")
    notes: str = Field(default="", alias="Notes")
