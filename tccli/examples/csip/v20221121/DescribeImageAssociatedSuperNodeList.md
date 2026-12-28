**Example 1: 查询镜像关联超级节点**



Input: 

```
tccli csip DescribeImageAssociatedSuperNodeList --cli-unfold-argument  \
    --MemberId mem-12e1se11 \
    --Id 180
```

Output: 
```
{
    "Response": {
        "NodeList": [
            {
                "ClientStatus": "ONLINE",
                "ClusterCaMd5": "814f********************471e26ae",
                "ClusterId": "cls-********",
                "NodeId": "eklet-subnet-********-orebkbhj",
                "NodeName": "eklet-subnet-9*******-orebkbhj",
                "OwnerAccountName": "****管理员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "RunStatus": "Running",
                "UniqueID": "024b377d****************a85820f8"
            }
        ],
        "TotalCount": 1,
        "RequestId": "8d07928e-7536-4597-bc03-c8c041cbbe3f"
    }
}
```

