**Example 1: GenerateInternalTable**



Input: 

```
tccli dlc GenerateInternalTable --cli-unfold-argument  \
    --TableBaseInfo.DatabaseName danielyyang \
    --TableBaseInfo.TableName myqqw \
    --TableBaseInfo.DatasourceConnectionName DataLakeCatalog \
    --Columns.0.Name id \
    --Columns.0.Type string \
    --Columns.0.Comment id \
    --Properties.0.Key write.upsert.enabled \
    --Properties.0.Value true \
    --UpsertKeys id
```

Output: 
```
{
    "Response": {
        "Execution": {
            "SQL": "CREATE TABLE IF NOT EXISTS `DataLakeCatalog`.`danielyyang`.`myqqw` (\n`id` string COMMENT 'id')\nPARTITIONED BY (bucket(4, `id`))\nTBLPROPERTIES ('format-version'='2', 'write.upsert.enabled'='true', 'write.update.mode'='merge-on-read', 'write.merge.mode'='merge-on-read', 'write.parquet.bloom-filter-enabled.column.id'='true', 'dlc.ao.data.govern.sorted.keys'='id', 'write.metadata.delete-after-commit.enabled'='true', 'write.metadata.previous-versions-max'='100', 'write.metadata.metrics.default'='full');"
        },
        "IsTIcebergSql": false,
        "RequestId": "e67bf71c-8117-40d9-9d6c-28468eeec3d8"
    }
}
```

**Example 2: 示例二**

示例二

Input: 

```
tccli dlc GenerateInternalTable --cli-unfold-argument  \
    --TableBaseInfo.DatabaseName default \
    --TableBaseInfo.TableName tb001 \
    --TableBaseInfo.DatasourceConnectionName DataLakeCatalog \
    --TableBaseInfo.TableComment wd test \
    --TableBaseInfo.Type table \
    --TableBaseInfo.TableFormat ICEBERG \
    --Columns.0.Name col \
    --Columns.0.Type string
```

Output: 
```
{
    "Response": {
        "Execution": {
            "SQL": "CREATE TABLE IF NOT EXISTS `DataLakeCatalog`.`default`.`tb001` (\n`col` string)\nCOMMENT 'wd test'\nTBLPROPERTIES ('write.metadata.delete-after-commit.enabled'='true', 'write.metadata.previous-versions-max'='100', 'write.metadata.metrics.default'='full', 'smart-optimizer.inherit'='none', 'smart-optimizer.written.enable'='enable', 'smart-optimizer.written.advance.compact-enable'='enable', 'smart-optimizer.written.advance.cow-compact-enable'='enable', 'smart-optimizer.written.advance.strategy'='binpack', 'smart-optimizer.written.advance.sort-order'='nulls', 'smart-optimizer.written.advance.min-input-files'='2', 'smart-optimizer.written.advance.target-file-size-bytes'='123', 'smart-optimizer.written.advance.delete-enable'='enable', 'smart-optimizer.written.advance.retain-last'='3', 'smart-optimizer.written.advance.before-days'='5', 'smart-optimizer.written.advance.expired-snapshots-interval-min'='1440', 'smart-optimizer.written.advance.remove-orphan-interval-min'='2880');"
        },
        "IsTIcebergSql": false,
        "RequestId": "ff1c480a-fa4b-43a5-a023-b78bc815a72e"
    }
}
```

