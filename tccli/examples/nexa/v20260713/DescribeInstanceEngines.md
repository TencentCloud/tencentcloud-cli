**Example 1: 示例1 查询实例全部引擎**

<p>不传 EngineType 返回全部已启用引擎</p>

Input: 

```
tccli nexa DescribeInstanceEngines --cli-unfold-argument  \
    --InstanceId tdsqlnexa-3wu8sxzosu
```

Output: 
```
{
    "Response": {
        "TotalCount": 2,
        "Items": [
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
        "RequestId": "b3453c0d-cc0b-4733-b1b0-842b46c4e882"
    }
}
```

**Example 2: 示例2 按引擎类型筛选**

<p>EngineType 只支持 Nexa/Analysis/Search，仅返回匹配的一条</p>

Input: 

```
tccli nexa DescribeInstanceEngines --cli-unfold-argument  \
    --InstanceId tdsqlnexa-3wu8sxzosu \
    --EngineType Nexa
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "Items": [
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
        "RequestId": "b3453c0d-cc0b-4733-b1b0-842b46c4e882"
    }
}
```

