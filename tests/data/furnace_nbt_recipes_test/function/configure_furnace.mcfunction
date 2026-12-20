
execute if block ~ ~-1 ~ minecraft:gold_block run scoreboard players set @s furnace_nbt_recipes.speed 8000
execute if block ~ ~-1 ~ minecraft:gold_block run data modify block ~ ~ ~ components."minecraft:custom_data".unjank.container_id set value "furnace_nbt_recipes_test:gold"
