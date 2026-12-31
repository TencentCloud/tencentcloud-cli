**Example 1: 查询连接器连接列表**

查询连接器连接列表

Input: 

```
tccli ckafka DescribeConnectResources --cli-unfold-argument  \
    --SelfBuilt True
```

Output: 
```
{
    "Response": {
        "Result": {
            "ConnectResourceList": [
                {
                    "ClickHouseConnectParam": null,
                    "CreateTime": "2026-12-03 14:35:25",
                    "CtsdbConnectParam": null,
                    "CurrentStep": "FINISH",
                    "DatahubTaskCount": 0,
                    "Description": "",
                    "DorisConnectParam": null,
                    "DtsConnectParam": null,
                    "ErrorMessage": "Connect execution endpoint is not configured correctly",
                    "EsConnectParam": null,
                    "KafkaConnectParam": {
                        "BrokerAddress": "10.0.0.27:9095",
                        "CrossNetResourceUniqueId": "kafka-cdc-1",
                        "CrossNetVpcSubNetId": "subnet-hn46th2q",
                        "IsUpdate": true,
                        "NetworkType": "CROSSNET",
                        "OriginalBrokerAddresses": "10.0.0.27:9095",
                        "Port": 9095,
                        "Region": "ap-guangzhou",
                        "Resource": "ccn-erys8oe9",
                        "SelfBuilt": true,
                        "ServiceVip": "10.0.0.27",
                        "UniqVpcId": "vpc-8r3c0f5x"
                    },
                    "MariaDBConnectParam": null,
                    "MongoDBConnectParam": null,
                    "MqttConnectParam": null,
                    "MySQLConnectParam": null,
                    "PostgreSQLConnectParam": null,
                    "ResourceId": "resource-y9nkqvb6",
                    "ResourceName": "jasonxjwang-cdc-1",
                    "SQLServerConnectParam": null,
                    "Status": 7,
                    "TaskProgress": 36,
                    "Type": "KAFKA"
                }
            ],
            "TotalCount": 3
        },
        "RequestId": "9552193f-441a-4b02-84b8-85598f76334c"
    }
}
```

