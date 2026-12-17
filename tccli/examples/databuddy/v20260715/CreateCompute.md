**Example 1: 创建DLC计算资源**



Input: 

```
tccli databuddy CreateCompute --cli-unfold-argument  \
    --WorkspaceId 17697667906247629 \
    --ResourceName openapi-bugfix-0827-03 \
    --ResourceType 2 \
    --BillType postpaid \
    --Config.ClusterType SPARK \
    --Config.ComputeType 1 \
    --Config.MLEnabled False \
    --Config.MaxCU 16 \
    --Config.MaxConcurrency 1 \
    --Config.MinCU 1 \
    --CreateType 1 \
    --EngineVersion Standard-S 1.1
```

Output: 
```
{
    "Response": {
        "Data": {
            "ResourceId": "res-df6e6207",
            "ComputeResourceId": "res-df6e6207"
        },
        "RequestId": "ee385e15-ff2e-4517-bb96-40de44fb62a2"
    }
}
```

**Example 2: 创建DORIS计算资源**



Input: 

```
tccli databuddy CreateCompute --cli-unfold-argument  \
    --WorkspaceId 17678671667189298 \
    --BillType postpaid \
    --Config.ClusterType DORIS \
    --Config.ComputeType 1 \
    --Config.Spec {"FeSpec":{"SpecName":"S_4_16_H","Count":3,"DiskSize":200},"BeSpec":{"SpecName":"S_4_16_H","Count":1,"DiskSize":800}} \
    --Config.SubnetId subnet-1pyzqrn6 \
    --Config.VpcId vpc-86lyyzkd \
    --CreateType 2 \
    --Description TCHouse-D按量计费-0819 \
    --EngineVersion 4.1 \
    --ResourceName TCHouse-Dsql查询勿删0820 \
    --ResourceType 3
```

Output: 
```
{
    "Response": {
        "Data": {
            "ResourceId": "res-08f8f345",
            "ComputeResourceId": "res-08f8f345"
        },
        "RequestId": "f8816444-7518-4617-be92-a77be3f87b90"
    }
}
```

**Example 3: 创建实时集群**



Input: 

```
tccli databuddy CreateCompute --cli-unfold-argument  \
    --WorkspaceId 17625100163628872 \
    --ResourceName api_debug_realtime_001 \
    --ResourceType 4 \
    --BillType postpaid \
    --Config.MaxCU 4 \
    --Config.SubnetId subnet-nfidmj74 \
    --Config.VpcId vpc-rp4vs2x1 \
    --Description 云API调测-实时集群
```

Output: 
```
{
    "Response": {
        "Data": {
            "ResourceId": "res-00700685",
            "ComputeResourceId": "res-00700685"
        },
        "RequestId": "790638e0-fac6-42ca-b209-4bf6a566aed9"
    }
}
```

**Example 4: 创建平台集群**



Input: 

```
tccli databuddy CreateCompute --cli-unfold-argument  \
    --WorkspaceId 17625100163628872 \
    --ResourceName api_debug_platform_001 \
    --ResourceType 1 \
    --BillType postpaid \
    --Config.AutoStartStop True \
    --Config.AutoStopSeconds 1800 \
    --Config.MaxCU 8 \
    --Config.MinCU 1 \
    --CreateType 2 \
    --Description 云API调测-平台集群
```

Output: 
```
{
    "Response": {
        "Data": {
            "ResourceId": "res-9829d2c2",
            "ComputeResourceId": "res-9829d2c2"
        },
        "RequestId": "4c813f94-7e43-4387-a1ad-4043c90cbef0"
    }
}
```

