from ast import Or
from typing import Optional, Any
from BaseClasses import MultiWorld


# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the category, False to disable it, or None to use the default behavior
def before_is_category_enabled(multiworld: MultiWorld, player: int, category_name: str) -> Optional[bool]:
    from ..Helpers import get_option_value

    if category_name == "Extraordinary Device":
        return (get_option_value(multiworld, player, "enable_ultimate_choice") >= 3) or (get_option_value(multiworld, player, "goal") == 3)

    if category_name == "Blocked Ultimate Choice":
        # If fishsanity == 0, all fish are disabled
        return get_option_value(multiworld, player, "enable_ultimate_choice") >= 1
    if category_name == "Blocked Soul Melter":
        # Rare Fish needs either rare (2) or legendary (3)
        return get_option_value(multiworld, player, "enable_ultimate_choice") >= 2
    if category_name == "Blocked Soul Melter EX":
        return get_option_value(multiworld, player, "enable_ultimate_choice") >= 3

    if category_name == "Character Snack":
        return get_option_value(multiworld, player, "gourmet_include_ally_foods") == True or get_option_value(multiworld, player, "enable_heroes_in_another_dimension") == True
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the item, False to disable it, or None to use the default behavior
def before_is_item_enabled(multiworld: MultiWorld, player: int, item:  dict[str, Any]) -> Optional[bool]:
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the location, False to disable it, or None to use the default behavior
def before_is_location_enabled(multiworld: MultiWorld, player: int, location:  dict[str, Any]) -> Optional[bool]:
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the event, False to disable it, or None to use the default behavior
def before_is_event_enabled(multiworld: MultiWorld, player: int, event:  dict[str, Any]) -> Optional[bool]:
    return None
