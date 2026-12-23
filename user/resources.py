
# Imports
from beet import Advancement, FunctionTag, JsonFile, Recipe
from stewbeet import Context, JsonDict, set_json_encoder

# Constants
COOKING_STATIONS = {"smelting": "furnace", "blasting": "blast_furnace", "smoking": "smoker"}


# Functions
def setup_resources(ctx: Context) -> None:
	ns: str = ctx.project_id
	version: str = ctx.project_version

	for kind, block in COOKING_STATIONS.items():
		menu = f"minecraft:{block}"
		station: JsonDict = {"type": "unjank:item", "item": {"id": menu}}
		ctx.data[ns].extra[f"unjank/recipe_category/{kind}.json"] = set_json_encoder(JsonFile({
			"menu_type": menu,
			"title": {"translate": f"gui.jei.category.{kind}"},
			"icon": station, "workstations": [station],
			"background": {
				"texture": f"minecraft:textures/gui/container/{block}.png", "texture_width": 256, "texture_height": 256,
				"u": 55, "v": 16, "width": 82, "height": 54,
			},
			"slots": {
				"input": {"role": "input", "x": 1, "y": 1, "slot": 0},
				"result": {"role": "output", "x": 61, "y": 19},
			},
		}))

	json_content: JsonDict = {
		"criteria": {"requirement": {
			"trigger": "minecraft:placed_block",
			"conditions": {"location": {"type": "minecraft:location_check", "predicate": {"block": {"blocks": f"#{ns}:furnaces"}}}},
		}},
		"requirements": [["requirement"]],
		"rewards": {"function": f"{ns}:v{version}/advancements/placed_furnace"},
	}
	ctx.data[ns].advancements[f"v{version}/placed_furnace"] = set_json_encoder(Advancement(json_content), max_level=-1)

	for tag in ("blasting_recipes", "configure_furnace", "disable_cooking", "recipes_used", "smelting_recipes", "smoking_recipes"):
		ctx.data[ns].function_tags[f"v1/{tag}"] = set_json_encoder(FunctionTag({"values":[]}))

	# Never cooked: a furnace pays the experience of the recipes listed in its RecipesUsed, and technical/default_xp lists this one
	ctx.data[ns].recipes["xp/1.0"] = set_json_encoder(Recipe({
		"type": "minecraft:smelting",
		"ingredient": "minecraft:command_block",
		"result": {"id": "minecraft:command_block"},
		"experience": 1.0,
		"cookingtime": 200,
	}))

