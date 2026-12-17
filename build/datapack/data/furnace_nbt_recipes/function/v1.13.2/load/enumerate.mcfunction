
#> furnace_nbt_recipes:v1.13.2/load/enumerate
#
# @within	#furnace_nbt_recipes:enumerate
#

# If current major is too low, take this whole version, so an older version's minor and patch do not stay
execute unless score #furnace_nbt_recipes.major load.status matches 1.. run scoreboard players set #furnace_nbt_recipes.patch load.status 2
execute unless score #furnace_nbt_recipes.major load.status matches 1.. run scoreboard players set #furnace_nbt_recipes.minor load.status 13
execute unless score #furnace_nbt_recipes.major load.status matches 1.. run scoreboard players set #furnace_nbt_recipes.major load.status 1

# If current minor is too low, take this minor and its patch (only if major is correct)
execute if score #furnace_nbt_recipes.major load.status matches 1 unless score #furnace_nbt_recipes.minor load.status matches 13.. run scoreboard players set #furnace_nbt_recipes.patch load.status 2
execute if score #furnace_nbt_recipes.major load.status matches 1 unless score #furnace_nbt_recipes.minor load.status matches 13.. run scoreboard players set #furnace_nbt_recipes.minor load.status 13

# If current patch is too low, set it to the current patch (only if major and minor are correct)
execute if score #furnace_nbt_recipes.major load.status matches 1 if score #furnace_nbt_recipes.minor load.status matches 13 unless score #furnace_nbt_recipes.patch load.status matches 2.. run scoreboard players set #furnace_nbt_recipes.patch load.status 2

