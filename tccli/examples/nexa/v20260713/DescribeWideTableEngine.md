**Example 1: 示例1 查询已建成的宽表引擎**

<p>返回宽表集群本地信息与上游逐节点磁盘明细</p>

Input: 

```
tccli nexa DescribeWideTableEngine --cli-unfold-argument  \
    --InstanceId tdsqlnexa-21zz6caq8y
```

Output: 
```
{
    "Response": {
        "AppId": 260206915,
        "Charset": "utf8mb4",
        "Cpu": 1,
        "CreateTime": "2026-11-03 15:48:54",
        "Enabled": true,
        "InstanceId": "tdsql3-1i5y6saxay",
        "KernelVersion": "21.6.4.0",
        "Memory": 2,
        "NodeCount": 3,
        "NodeItems": [
            {
                "DataDisk": 50,
                "Ip": "25.1.2.219",
                "LogDisk": 20,
                "NodeId": "node-tdsql3-1i5y6saxay-001",
                "NodeName": "hybrid-2",
                "NodeStatus": "running"
            }
        ],
        "Region": "ap-guangzhou",
        "Status": "restarting",
        "StorageType": "CLOUD_SSD",
        "UpstreamUnreachable": false,
        "VPort": 4408,
        "Vip": "172.16.0.17",
        "RequestId": "8267ec15-2164-40e1-ab20-60909fb0ff1f"
    }
}
```

**Example 2: 示例2 查询未启用宽表引擎的实例**

<p>未启用或未建成时 Enabled=false，其余字段为空值，不返回错误</p>

Input: 

```
tccli nexa DescribeWideTableEngine --cli-unfold-argument  \
    --InstanceId tdsqlnexa-21zz6caq8y
```

Output: 
```
{
    "Response": {
        "Enabled": false,
        "InstanceId": "",
        "Region": "",
        "AppId": 0,
        "Charset": "",
        "Vip": "",
        "VPort": 0,
        "Status": "",
        "StorageType": "",
        "KernelVersion": "",
        "Cpu": 0,
        "Memory": 0,
        "NodeCount": 0,
        "NodeItems": [],
        "CreateTime": "",
        "UpstreamUnreachable": false,
        "RequestId": "b3453c0d-cc0b-4733-b1b0-842b46c4e882"
    }
}
```

