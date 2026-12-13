**Example 1: 展示所有集群信息**



Input: 

```
tccli goosefs ListClusters --cli-unfold-argument  \
    --Offset 0 \
    --Limit 1
```

Output: 
```
{
    "Response": {
        "ClusterInfoList": [
            {
                "ClientNodeCount": 0,
                "ClusterDeployType": "FULLY_MANAGED_CLUSTER",
                "ClusterId": "g_cvm_*****f0c",
                "CreateTime": "2026-03-05T17:04:17+08:00",
                "DataCapacity": 6144,
                "MasterNodeCount": 9,
                "ModifyTime": "2026-03-05T17:07:56+08:00",
                "Name": "默认实例_1772701441",
                "OwnerUin": 2832740000,
                "SoftVersion": "GooseFS-1.*****",
                "Status": "ACTIVE",
                "SubnetId": "subnet-8tyr****",
                "Tag": [],
                "Type": "goosefs",
                "VpcId": "vpc-helj****",
                "WorkerNodeCount": 2,
                "Zone": "ap-beijing-7"
            }
        ],
        "TotalCount": 1,
        "RequestId": "fc2450bd-35b6-4f3a-b1ae-8eb5c994a238"
    }
}
```

