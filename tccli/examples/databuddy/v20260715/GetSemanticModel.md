**Example 1: GetSemanticModel**



Input: 

```
tccli databuddy GetSemanticModel --cli-unfold-argument  \
    --Id 407 \
    --Name mock_order_model \
    --WorkspaceId 17697410068842890
```

Output: 
```
{
    "Response": {
        "Data": {
            "Model": {
                "CatalogId": "0",
                "CatalogName": "",
                "CreateSourceType": 2,
                "CreateTime": "1776651903000",
                "CreateUserId": "700002164618",
                "CreateUserName": "wedata30-dev@tencent.com",
                "Description": "yaml_lc_5",
                "Id": "407",
                "Label": "yaml_lc_5_label",
                "LogicalViewList": [],
                "MainNode": {
                    "CatalogName": "c4",
                    "DatabaseName": "wedata_dev",
                    "Id": "157",
                    "TableName": "customer"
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
                                        "ColAttributeType": 1,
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
                "PermissionPoints": [
                    1
                ],
                "PermissionStatus": 1,
                "PublishTime": "",
                "PublishUserId": "",
                "PublishUserName": "",
                "RelatedDimensionList": [
                    {
                        "ColName": "birthdate",
                        "Description": "",
                        "DictCodeId": "",
                        "Id": "1",
                        "Label": "nq_dim1",
                        "LogicalViewId": "0",
                        "LogicalViewName": "",
                        "Name": "nq_dim1",
                        "Owner": "",
                        "OwnerId": "700002164618",
                        "SourceCategory": 0,
                        "SourceId": "156",
                        "Type": 2,
                        "UpdateTime": ""
                    }
                ],
                "RelatedMetricIdList": [],
                "RelatedMetricList": [],
                "TableList": [
                    {
                        "CatalogName": "c4",
                        "DatabaseName": "wedata_dev",
                        "Id": "156",
                        "TableName": "customer2"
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
        },
        "RequestId": "0f596802-1be4-47a4-adff-2bac3d185b72"
    }
}
```

