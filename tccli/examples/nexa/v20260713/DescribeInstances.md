**Example 1: 示例1 查询实例列表**

<p>按分页参数 Limit=1 查询实例列表，返回 1 条运行中实例的概要信息及其引擎配置</p>

Input: 

```
tccli nexa DescribeInstances --cli-unfold-argument  \
    --Limit 1
```

Output: 
```
{
    "Response": {
        "TotalCount": 13,
        "Items": [
            {
                "InstanceId": "tdsqlnexa-3wu8sxzosu",
                "InstanceName": "ryan_ap",
                "Region": "ap-guangzhou",
                "Zone": "ap-guangzhou-7",
                "Zones": [
                    "ap-guangzhou-7"
                ],
                "Status": "running",
                "StatusDesc": "运行中",
                "Cpu": 1,
                "Memory": 2,
                "DiskSize": 100,
                "DiskType": "CLOUD_SSD",
                "VpcId": "vpc-777724wx",
                "SubnetId": "subnet-f2mnqyt4",
                "Vip": "172.16.32.3",
                "VPort": 3306,
                "DeployMode": "HighAvailability",
                "Engines": [
                    {
                        "EngineType": "Analysis",
                        "Cpu": 1,
                        "Memory": 2,
                        "NodeCount": 2,
                        "KernelVersion": "1.2507.1.0",
                        "DiskSize": 100,
                        "DiskType": "CLOUD_SSD",
                        "Vip": "172.16.32.3",
                        "VPort": 6008,
                        "CreateTime": "2026-11-23 15:23:41"
                    },
                    {
                        "EngineType": "Nexa",
                        "Cpu": 1,
                        "Memory": 2,
                        "NodeCount": 1,
                        "KernelVersion": "1.2507.1.0",
                        "DiskSize": 100,
                        "DiskType": "CLOUD_SSD",
                        "Vip": "172.16.32.3",
                        "VPort": 3306,
                        "CreateTime": "2026-11-23 15:23:41"
                    }
                ],
                "AllowedActions": [
                    "ModifyInstanceName",
                    "IsolateInstances",
                    "AddInstanceEngines",
                    "RemoveInstanceEngines",
                    "RestartInstanceEngines",
                    "ModifyInstanceSpec",
                    "ModifyInstanceParameters",
                    "EnableInstanceNTS",
                    "DisableInstanceNTS",
                    "ModifyInstanceNTSSpec"
                ],
                "CreateTime": "2026-11-23 15:21:24"
            }
        ],
        "RequestId": "b3453c0d-cc0b-4733-b1b0-842b46c4e882"
    }
}
```

