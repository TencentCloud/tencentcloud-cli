**Example 1: 查询本地镜像关联容器资产**



Input: 

```
tccli csip DescribeLocalImageAssociatedContainerList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --Id 3107
```

Output: 
```
{
    "Response": {
        "ContainerList": [
            {
                "ClusterCaMd5": "2d7d2b78d2b825b3bd1c5f9e66e16b02",
                "ClusterId": "cls-8zpdqrfe",
                "ClusterName": "11",
                "ClusterStatus": "Running",
                "Cmd": "",
                "ContainerId": "97c3ae3b0de72a1e1661f3f7808f7f86bf0b2118d73cbc65d232ff4fe2ec3b85",
                "ContainerName": "csi-attacher",
                "OwnerAccountName": "成*******1",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "PodId": "3c42115b8ab18ed8ad7532586b369d6d",
                "PodIp": "172.16.16.64",
                "PodName": "csi-cbs-controller-5c765cbb87-8xd22"
            }
        ],
        "TotalCount": 1,
        "RequestId": "0f57e8d0-5387-4aa7-a82c-6459b29cae07"
    }
}
```

