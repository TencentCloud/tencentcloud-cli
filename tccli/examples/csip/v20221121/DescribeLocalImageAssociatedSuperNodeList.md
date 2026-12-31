**Example 1: 查询本地镜像关联超级节点**



Input: 

```
tccli csip DescribeLocalImageAssociatedSuperNodeList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --Id 3347 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "NodeList": [
            {
                "CidrBlock": "172.16.0.0/20",
                "ClientStatus": "ONLINE",
                "ClusterCaMd5": "814fe1612b3df5b197bf9129471e26ae",
                "ClusterId": "cls-pde9e0s0",
                "InstanceId": "eklet-subnet-9hwe9oeo-orebkbhj",
                "InstanceName": "eklet-subnet-9hwe9oeo-orebkbhj",
                "NodeId": "eklet-subnet-9hwe9oeo-orebkbhj",
                "NodeName": "eklet-subnet-9hwe9oeo-orebkbhj",
                "OwnerAccountName": "多*****员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "RunStatus": "Running",
                "UniqueID": "024b377d3781a4265e5089b9a85820f8"
            }
        ],
        "TotalCount": 3,
        "RequestId": "63e192a3-6085-4bc5-959c-e94deafbec3f"
    }
}
```

