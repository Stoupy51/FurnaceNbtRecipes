
#> furnace_nbt_recipes:v1.14.0/advancements/check_for_furnaces/new_furnace
#
# @executed	align xyz & positioned ~.5 ~.5 ~.5 & positioned ~ ~-.5 ~
#
# @within	furnace_nbt_recipes:v1.14.0/advancements/check_for_furnaces/try_place_marker [ align xyz & positioned ~.5 ~.5 ~.5 & positioned ~ ~-.5 ~ ]
#

# A furnace is configured once, the tick it starts being tracked, so driving one costs nothing afterwards
tag @s add furnace_nbt_recipes.furnace
data merge entity @s {data:{name:"Furnace NBT Recipes: tracked furnace"}}
scoreboard players set @s furnace_nbt_recipes.speed 1000
function #furnace_nbt_recipes:v1/configure_furnace

execute if block ~ ~ ~ minecraft:furnace unless data block ~ ~ ~ components."minecraft:custom_data".unjank.container_id run data modify block ~ ~ ~ components."minecraft:custom_data".unjank.container_id set value "furnace_nbt_recipes:smelting"
execute if block ~ ~ ~ minecraft:blast_furnace unless data block ~ ~ ~ components."minecraft:custom_data".unjank.container_id run data modify block ~ ~ ~ components."minecraft:custom_data".unjank.container_id set value "furnace_nbt_recipes:blasting"
execute if block ~ ~ ~ minecraft:smoker unless data block ~ ~ ~ components."minecraft:custom_data".unjank.container_id run data modify block ~ ~ ~ components."minecraft:custom_data".unjank.container_id set value "furnace_nbt_recipes:smoking"

