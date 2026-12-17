**Example 1: 查询计算资源详情**



Input: 

```
tccli databuddy GetCompute --cli-unfold-argument  \
    --WorkspaceId ws-001 \
    --ComputeResourceId res-001
```

Output: 
```
{
    "Response": {
        "Data": {
            "BasicInfo": {
                "ResourceId": "res-c319c0a4",
                "ResourceName": "studio",
                "ResourceType": 2,
                "ResourceStatus": 3,
                "ExecAvailableStatus": 1,
                "ClusterType": "SPARK",
                "EngineId": "DataEngine-ls9gctqk",
                "FlinkSQLStatus": 0,
                "ComputeResourceId": "res-c319c0a4"
            },
            "BillType": "prepaid",
            "Creator": "100000000001",
            "CreateTime": "1784017618630",
            "UpdateTime": "1784018282114",
            "ExpirationTime": "1815553618630",
            "Description": "交互式分析集群",
            "ResourceConfig": {
                "MinCU": 1,
                "MaxCU": 64,
                "AutoStartStop": true,
                "AutoStopSeconds": 600,
                "MaxInstances": 1,
                "MinInstances": 1,
                "SingleInstanceQuota": 64,
                "MaxConcurrency": 1,
                "InstanceType": "",
                "InstanceCount": 0,
                "ComputeType": 1,
                "MLEnabled": false,
                "ClusterType": "SPARK",
                "VpcId": "vpc-mbwxhwfp",
                "SubnetId": "subnet-2apfr2g6",
                "Spec": "",
                "SpecSnapshot": "",
                "Ext": "{\"source\":\"\"}",
                "BoundResourceId": "",
                "BoundComputeResourceId": ""
            },
            "EngineId": "DataEngine-ls9gctqk",
            "EngineRegion": "ap-guangzhou",
            "Capabilities": [
                "read",
                "edit",
                "manage",
                "run",
                "stop",
                "use",
                "delete"
            ],
            "AccessInfos": [
                {
                    "AccessType": 1,
                    "AccessConnectionDetail": "jdbc:dlc:dlc.tencentcloudapi.com?task_type=SparkSQLTask&database_name=default&datasource_connection_name=DataLakeCatalog&region=ap-guangzhou&data_engine_name=studio"
                }
            ],
            "PayInfo": {
                "TimeSpan": 1,
                "TimeUnit": "m",
                "AutoRenew": 1
            }
        },
        "RequestId": "d28b4aa5-262a-4fb3-87d8-87c036b6341a"
    }
}
```

