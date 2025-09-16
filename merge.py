import polars as pl
from deltalake import DeltaTable


delta_table = DeltaTable("delta_json")

merger = delta_table.merge(
    pl.DataFrame(
        {
            "id": [4, 5, 6],
            "name": ["John Doe", "Jane Smith", "Alice Johnson"],
            "age": [31, 26, 29],  # Updated ages
            "email": ["john.doe@example.com", "jane.smith@example.com", "alice.johnson@example.com"],
        }
    ),
    source_alias="source",
    target_alias="target",
    predicate="source.id == target.id",
)


print(merger.when_matched_update_all().when_not_matched_insert_all().execute())

print(pl.read_delta("delta_json"))
