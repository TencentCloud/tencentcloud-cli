**Example 1: 示例**



Input: 

```
tccli wedata DescribeTableMetasWithoutColumn --cli-unfold-argument  \
    --PageNumber 1 \
    --PageSize 11
```

Output: 
```
{
    "Response": {
        "TableMetas": [
            {
                "AssetAuditStatus": "pass",
                "AssetCode": "tbl_hLMOdOew_9sJj3EGyB44oQ",
                "AssetLevel": 20,
                "AssetStatus": 0,
                "CreateTime": "2026-01-20T15:39:21+08:00",
                "DataLayerName": "",
                "DataLayerUuid": "",
                "DatabaseId": "LVbhvS7qG7kNg1iMy3AdMA",
                "DatabaseName": "wedata",
                "DatasourceDisplayName": "tchouse-d_cdwdoris-9d7uwbco.wedata",
                "DatasourceId": 65366,
                "DatasourceName": "tchouse-d_cdwdoris-9d7uwbco",
                "Description": "",
                "FavoriteCount": 0,
                "HasAdminAuthority": false,
                "HasBizPermission": true,
                "HasFavorite": false,
                "IsPartitionTable": 0,
                "IsView": false,
                "LikeCount": 0,
                "MetaCrawlType": "TABLE",
                "MetastoreType": "TCHOUSE_D",
                "ModifyTime": "2026-01-20T15:39:21+08:00",
                "OwnerProjectId": "3107266562409504768;3107313458352103424;3107479945836949504;3107651119040622592;3117251582943436800;3116039179174027264;3118620391711633408;3118937352547004416;3116445101415342080;3120108950318673920;3120496879297818624;3120751877925249024;3120815667819716608;3124448177548042240;3124453532540006400;3124847224872116224;3124850085739765760;3125046240469721088;3126147953184350208;3126462741922914304;3126525406720499712;3127723743247900672;3127955181587177472;3129101594795778048;3129446484929052672;2803351237108269056;3130243158161129472;3130266233663463424;3134620611897884672;3134596935102136320;3145101322294611968;3197263226677186560",
                "PartitionColumns": [],
                "ProjectDisplayName": "无归属",
                "ProjectId": "",
                "ProjectName": "",
                "StorageSize": 0,
                "StorageSizeWithUnit": "0B",
                "TableHeat": {
                    "DayTime": "2026-04-20T00:00:00+08:00",
                    "Heat": 0,
                    "MaxHeat": 0,
                    "TableId": "hLMOdOew_9sJj3EGyB44oQ"
                },
                "TableId": "hLMOdOew_9sJj3EGyB44oQ",
                "TableName": "aaaaalina_table012011111111111",
                "TableOwnerName": "",
                "TableProperties": [
                    {
                        "Key": "TABLE_CAT",
                        "Value": "wedata"
                    }
                ],
                "TablePropertyScore": {
                    "Average": 76.75,
                    "DayTime": "2026-04-20T00:00:00+08:00",
                    "Integrity": 77,
                    "Normative": 0,
                    "Safety": 30,
                    "Stability": 100,
                    "TableId": "hLMOdOew_9sJj3EGyB44oQ",
                    "Timeliness": 100
                },
                "TechnologyType": "TCHOUSE_D"
            }
        ],
        "TotalCount": 200,
        "RequestId": "ea919799-1f08-4ce3-9866-5228e5173b38"
    }
}
```

