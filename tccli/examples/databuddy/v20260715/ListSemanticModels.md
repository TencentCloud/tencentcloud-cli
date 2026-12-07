**Example 1: ListSemanticModels1**



Input: 

```
tccli databuddy ListSemanticModels --cli-unfold-argument  \
    --WorkspaceId 17623497097012366 \
    --IdList 5001 \
    --KeyWord order \
    --OwnerList mock-owner-001 \
    --UpdateUserList mock-updater-001 \
    --StartUpdateTime 1356787654345 \
    --EndUpdateTime 1356787654345 \
    --MetadataStatusList 1 \
    --OrderByUpdateTime desc \
    --PageNumber 1 \
    --PageSize 20 \
    --OrderBys.0.Direction Desc \
    --OrderBys.0.Name UpdateTime
```

Output: 
```
{
    "Response": {
        "Data": {
            "DisableTotalCount": 0,
            "Items": [],
            "Models": [],
            "PageNumber": 1,
            "PageSize": 20,
            "PublishTotalCount": 0,
            "TotalCount": 0,
            "TotalPageNumber": 0
        },
        "RequestId": "d433559c-be8a-4efd-84f4-7dcf7f182b43"
    }
}
```

**Example 2: ListSemanticModels2**



Input: 

```
tccli databuddy ListSemanticModels --cli-unfold-argument  \
    --WorkspaceId 17623497097012366 \
    --PageNumber 1 \
    --PageSize 20
```

Output: 
```
{
    "Response": {
        "Data": {
            "DisableTotalCount": 0,
            "Items": [
                {
                    "CatalogId": "0",
                    "CatalogName": "",
                    "CatalogSource": "METALAKE",
                    "CreateSourceType": 2,
                    "CreateTime": "1776651903000",
                    "CreateUserId": "700002164618",
                    "CreateUserName": "wedata30-dev@tencent.com",
                    "DatasourceType": "",
                    "Description": "yaml_lc_5",
                    "Id": "407",
                    "Label": "yaml_lc_5_label",
                    "LogicalViewList": [],
                    "MainNode": {
                        "AccessType": 2,
                        "CatalogName": "c4",
                        "DatabaseName": "wedata_dev",
                        "DatasourceId": "",
                        "DatasourceName": "",
                        "Id": "157",
                        "TableName": "customer",
                        "TableType": "METALAKE"
                    },
                    "MetadataStatus": 1,
                    "Name": "yaml_lc_5",
                    "NodeTree": {
                        "EdgeList": [
                            {
                                "EdgeId": "xy-edge__c4.wedata_dev.customerSourcec4.wedata_dev.customer-c4.wedata_dev.customer2Targetc4.wedata_dev.customer2",
                                "EdgeRelationList": [
                                    {
                                        "SourceNodeColName": "customer_id",
                                        "TargetNodeColName": "customer_id"
                                    }
                                ],
                                "EdgeType": "cusEdge",
                                "JoinDescription": "",
                                "JoinName": "",
                                "SourceHandle": "Sourcec4.wedata_dev.customer",
                                "SourceNodeId": "c4.wedata_dev.customer",
                                "TargetHandle": "Targetc4.wedata_dev.customer2",
                                "TargetNodeId": "c4.wedata_dev.customer2"
                            }
                        ],
                        "NodeList": [
                            {
                                "NodeData": {
                                    "AccessType": 2,
                                    "CatalogName": "c4",
                                    "ColList": [
                                        {
                                            "ColAttributeType": 2,
                                            "ColDesc": "",
                                            "ColName": "customer_id",
                                            "ColType": "integer",
                                            "DictCodeId": "",
                                            "DictCodeName": "",
                                            "DimensionLabel": "",
                                            "DimensionName": "",
                                            "Expression": "",
                                            "ExpressionId": "0",
                                            "IsExpression": false,
                                            "PartitionCol": false,
                                            "Selected": false,
                                            "TimePrecision": 0
                                        }
                                    ],
                                    "DatabaseId": "",
                                    "DatabaseName": "wedata_dev",
                                    "DatasourceId": "",
                                    "DatasourceName": "",
                                    "ExpressionList": [],
                                    "LogicalViewId": "0",
                                    "MainNode": true,
                                    "SourceCategory": 0,
                                    "TableDesc": "",
                                    "TableId": "c4.wedata_dev.customer@251436191_ap-guangzhou_TABLE",
                                    "TableName": "customer",
                                    "TableNameCn": "",
                                    "TableType": "Unknown"
                                },
                                "NodeId": "c4.wedata_dev.customer",
                                "NodeType": "cusNode",
                                "Position": "{\"x\":100,\"y\":100}"
                            }
                        ]
                    },
                    "OwnerId": "700002164618",
                    "OwnerName": "wedata30-dev@tencent.com",
                    "OwnerUserId": "700002164618",
                    "PermissionPoints": [],
                    "PermissionStatus": 1,
                    "PublishTime": "",
                    "PublishUserId": "",
                    "PublishUserName": "",
                    "RelatedDimensionList": [],
                    "RelatedMetricIdList": [],
                    "RelatedMetricList": [],
                    "TableList": [
                        {
                            "AccessType": 2,
                            "CatalogName": "c4",
                            "DatabaseName": "wedata_dev",
                            "DatasourceId": "",
                            "DatasourceName": "",
                            "Id": "0",
                            "TableName": "customer",
                            "TableType": "Unknown"
                        }
                    ],
                    "Tags": [],
                    "TenantId": "251436191",
                    "UniqueId": "d53ab3d49079eabc5fe2f741287b18d239b6be47ff60ad57ab95d86079bb1fea",
                    "UpdateTime": "1776651903000",
                    "UpdateUserId": "700002164618",
                    "UpdateUserName": "wedata30-dev@tencent.com",
                    "UserId": "700002164618",
                    "WorkspaceId": "17623497097012366",
                    "WorkspaceName": "dev联调使用项目空间",
                    "YamlId": "0"
                }
            ],
            "Models": [
                {
                    "CatalogId": "0",
                    "CatalogName": "",
                    "CatalogSource": "METALAKE",
                    "CreateSourceType": 2,
                    "CreateTime": "1776651903000",
                    "CreateUserId": "700002164618",
                    "CreateUserName": "wedata30-dev@tencent.com",
                    "DatasourceType": "",
                    "Description": "yaml_lc_5",
                    "Id": "407",
                    "Label": "yaml_lc_5_label",
                    "LogicalViewList": [],
                    "MainNode": {
                        "AccessType": 2,
                        "CatalogName": "c4",
                        "DatabaseName": "wedata_dev",
                        "DatasourceId": "",
                        "DatasourceName": "",
                        "Id": "157",
                        "TableName": "customer",
                        "TableType": "METALAKE"
                    },
                    "MetadataStatus": 1,
                    "Name": "yaml_lc_5",
                    "NodeTree": {
                        "EdgeList": [
                            {
                                "EdgeId": "xy-edge__c4.wedata_dev.customerSourcec4.wedata_dev.customer-c4.wedata_dev.customer2Targetc4.wedata_dev.customer2",
                                "EdgeRelationList": [
                                    {
                                        "SourceNodeColName": "customer_id",
                                        "TargetNodeColName": "customer_id"
                                    }
                                ],
                                "EdgeType": "cusEdge",
                                "JoinDescription": "",
                                "JoinName": "",
                                "SourceHandle": "Sourcec4.wedata_dev.customer",
                                "SourceNodeId": "c4.wedata_dev.customer",
                                "TargetHandle": "Targetc4.wedata_dev.customer2",
                                "TargetNodeId": "c4.wedata_dev.customer2"
                            }
                        ],
                        "NodeList": [
                            {
                                "NodeData": {
                                    "AccessType": 2,
                                    "CatalogName": "c4",
                                    "ColList": [
                                        {
                                            "ColAttributeType": 2,
                                            "ColDesc": "",
                                            "ColName": "customer_id",
                                            "ColType": "integer",
                                            "DictCodeId": "",
                                            "DictCodeName": "",
                                            "DimensionLabel": "",
                                            "DimensionName": "",
                                            "Expression": "",
                                            "ExpressionId": "0",
                                            "IsExpression": false,
                                            "PartitionCol": false,
                                            "Selected": false,
                                            "TimePrecision": 0
                                        }
                                    ],
                                    "DatabaseId": "",
                                    "DatabaseName": "wedata_dev",
                                    "DatasourceId": "",
                                    "DatasourceName": "",
                                    "ExpressionList": [],
                                    "LogicalViewId": "0",
                                    "MainNode": true,
                                    "SourceCategory": 0,
                                    "TableDesc": "",
                                    "TableId": "c4.wedata_dev.customer@251436191_ap-guangzhou_TABLE",
                                    "TableName": "customer",
                                    "TableNameCn": "",
                                    "TableType": "Unknown"
                                },
                                "NodeId": "c4.wedata_dev.customer",
                                "NodeType": "cusNode",
                                "Position": "{\"x\":100,\"y\":100}"
                            }
                        ]
                    },
                    "OwnerId": "700002164618",
                    "OwnerName": "wedata30-dev@tencent.com",
                    "OwnerUserId": "700002164618",
                    "PermissionPoints": [],
                    "PermissionStatus": 1,
                    "PublishTime": "",
                    "PublishUserId": "",
                    "PublishUserName": "",
                    "RelatedDimensionList": [],
                    "RelatedMetricIdList": [],
                    "RelatedMetricList": [],
                    "TableList": [
                        {
                            "AccessType": 2,
                            "CatalogName": "c4",
                            "DatabaseName": "wedata_dev",
                            "DatasourceId": "",
                            "DatasourceName": "",
                            "Id": "0",
                            "TableName": "customer",
                            "TableType": "Unknown"
                        }
                    ],
                    "Tags": [],
                    "TenantId": "251436191",
                    "UniqueId": "d53ab3d49079eabc5fe2f741287b18d239b6be47ff60ad57ab95d86079bb1fea",
                    "UpdateTime": "1776651903000",
                    "UpdateUserId": "700002164618",
                    "UpdateUserName": "wedata30-dev@tencent.com",
                    "UserId": "700002164618",
                    "WorkspaceId": "17623497097012366",
                    "WorkspaceName": "dev联调使用项目空间",
                    "YamlId": "0"
                }
            ],
            "PageNumber": 1,
            "PageSize": 20,
            "PublishTotalCount": 13,
            "TotalCount": 13,
            "TotalPageNumber": 1
        },
        "RequestId": "87e9537d-7206-4217-bace-40d1c1f833f6"
    }
}
```

