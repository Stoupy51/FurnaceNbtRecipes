
#> furnace_nbt_recipes:v1.13.2/load/resolve
#
# @within	#furnace_nbt_recipes:resolve
#

# If correct version, load the datapack
execute if score #furnace_nbt_recipes.major load.status matches 1 if score #furnace_nbt_recipes.minor load.status matches 13 if score #furnace_nbt_recipes.patch load.status matches 2 run function furnace_nbt_recipes:v1.13.2/load/main

