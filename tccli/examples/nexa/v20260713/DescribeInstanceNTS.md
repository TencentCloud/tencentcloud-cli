**Example 1: 示例1 查询未开启 NTS 的实例**

<p>未开启时 Status=disabled，规格与节点数为 0，CreateTime 为空</p>

Input: 

```
tccli nexa DescribeInstanceNTS --cli-unfold-argument  \
    --InstanceId tdsqlnexa-hlmis62ibm
```

Output: 
```
{
    "Response": {
        "InstanceId": "tdsqlnexa-hlmis62ibm",
        "Status": "disabled",
        "StatusDesc": "未开启",
        "Cpu": 0,
        "Memory": 0,
        "NodeCount": 0,
        "Version": "1.2507.1.0",
        "CreateTime": "",
        "RequestId": "0ee03a05-d85b-4988-abd1-12b6787b56bc"
    }
}
```

**Example 2: 示例2 查询已开启 NTS 的实例**

<p>NodeCount = ntsmaster 固定 2 节点 + nts 节点数</p>

Input: 

```
tccli nexa DescribeInstanceNTS --cli-unfold-argument  \
    --InstanceId tdsqlnexa-hlmis62ibm
```

Output: 
```
{
    "Response": {
        "InstanceId": "tdsqlnexa-hlmis62ibm",
        "Status": "running",
        "StatusDesc": "运行中",
        "Cpu": 2,
        "Memory": 8,
        "NodeCount": 4,
        "Version": "1.2507.1.0",
        "CreateTime": "2026-11-10 19:21:27",
        "RequestId": "8b1b0a45-6a15-4bbf-9c76-1b0d4bb8d7cd"
    }
}
```

