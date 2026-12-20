
# Imports
from beet import Context
from stewbeet import write_versioned_function

from user.resources import COOKING_STATIONS


# Functions
def setup_check_for_furnaces_functions(ctx: Context) -> None:
	ns: str = ctx.project_id
	version: str = ctx.project_version

	write_versioned_function("advancements/check_for_furnaces/look_all", f"""
# Look at where the block has been placed
execute positioned ~ ~8 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~7 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~6 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~5 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~4 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~3 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~2 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~1 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~-1 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~-2 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~-3 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~-4 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~-5 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~-6 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~-7 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
execute positioned ~ ~-8 ~ run function {ns}:v{version}/advancements/check_for_furnaces/look_layer
""")

	write_versioned_function("advancements/check_for_furnaces/look_layer", f"""
# Look at where the block has been placed
execute positioned ~-8 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-8 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~-7 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-7 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~-6 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-6 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~-5 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-5 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~-4 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-4 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~-3 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-3 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~-2 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-2 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~-1 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~-1 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~0 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~0 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~8 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~8 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~7 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~7 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~6 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~6 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~5 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~5 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~4 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~4 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~3 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~3 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~2 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~2 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker

execute positioned ~1 ~ ~-8 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~-7 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~-6 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~-5 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~-4 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~-3 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~-2 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~-1 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~00 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~01 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~02 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~03 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~04 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~05 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~06 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~07 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker
execute positioned ~1 ~ ~08 if block ~ ~ ~ #{ns}:furnaces run function {ns}:v{version}/advancements/check_for_furnaces/try_place_marker



""")

	write_versioned_function("advancements/check_for_furnaces/try_place_marker", f"""
execute align xyz positioned ~.5 ~.5 ~.5 unless entity @e[tag={ns}.furnace,distance=..0.75] positioned ~ ~-.5 ~ summon marker run function {ns}:v{version}/advancements/check_for_furnaces/new_furnace
""")

	write_versioned_function("advancements/check_for_furnaces/new_furnace", f"""
# A furnace is configured once, the tick it starts being tracked, so driving one costs nothing afterwards
tag @s add {ns}.furnace
data merge entity @s {{data:{{name:"Furnace NBT Recipes: tracked furnace"}}}}
scoreboard players set @s {ns}.speed 1000
function #{ns}:v1/configure_furnace
""")
	container = 'components."minecraft:custom_data".unjank.container_id'
	for kind, block in COOKING_STATIONS.items():
		write_versioned_function("advancements/check_for_furnaces/new_furnace", f"""
execute if block ~ ~ ~ minecraft:{block} unless data block ~ ~ ~ {container} run data modify block ~ ~ ~ {container} set value "{ns}:{kind}"
""".strip())

