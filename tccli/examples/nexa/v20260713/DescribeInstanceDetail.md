**Example 1: 示例1 查询实例详情**

<p>查询指定实例的详情，返回实例规格、网络信息、两个引擎（Analysis 与 Nexa）的配置以及当前可执行的操作列表</p>

Input: 

```
tccli nexa DescribeInstanceDetail --cli-unfold-argument  \
    --InstanceId tdsqlnexa-3wu8sxzosu
```

Output: 
```
{
    "Response": {
        "InstanceId": "tdsqlnexa-3wu8sxzosu",
        "InstanceName": "ryan_ap",
        "Region": "ap-guangzhou",
        "Zone": "ap-guangzhou-7",
        "Zones": [
            "ap-guangzhou-7"
        ],
        "Status": "running",
        "StatusDesc": "运行中",
        "NodeCount": 10,
        "Cpu": 1,
        "Memory": 2,
        "DiskSize": 100,
        "DiskType": "CLOUD_SSD",
        "KernelVersion": "1.2507.1.0",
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
        "EnableGooseFS": false,
        "EnableEncryption": false,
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
        "CreateTime": "2026-11-23 15:21:24",
        "UpdateTime": "2026-11-23 19:08:20",
        "RequestId": "b3453c0d-cc0b-4733-b1b0-842b46c4e882"
    }
}
```

