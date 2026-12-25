CATALOG = "retail_dev"

LANDING_VOLUME = f"/Volumes/{CATALOG}/bronze/raw_files"
CHECKPOINT_VOLUME = f"/Volumes/{CATALOG}/bronze/checkpoints"

ORDER_SOURCES = {
    "bright_home" : {
        "format" : "csv",
        "source_path" : f"{LANDING_VOLUME}/bright_home_orders",
        "target_table" : f"{CATALOG}.bronze.bright_home_orders",
        "checkpoint_path" : f"{CHECKPOINT_VOLUME}/bright_home_orders",
        "options" : {
            "header" : "true"
        }
    },
    "lumina_sports" : {
        "format" : "csv",
        "source_path" : f"{LANDING_VOLUME}/lumina_sports_orders",
        "target_table" : f"{CATALOG}.bronze.lumina_sports_orders",
        "checkpoint_path" : f"{CHECKPOINT_VOLUME}/lumina_sports_orders",
        "options" : {
            "header" : "true"
        }
    },
    "northstar_outfitters" : {
        "format" : "json",
        "source_path" : f"{LANDING_VOLUME}/northstar_outfitters_orders",
        "target_table" : f"{CATALOG}.bronze.northstar_outfitters_orders",
        "checkpoint_path" : f"{CHECKPOINT_VOLUME}/northstar_outfitters_orders",
        "options" : {}
    }
}