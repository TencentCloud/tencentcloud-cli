**Example 1: 查询本地镜像关联资产数**



Input: 

```
tccli csip DescribeLocalImageAssociatedAssetCount --cli-unfold-argument  \
    --Id 1089101 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "ImageCountList": [
            {
                "ClusterCount": 1,
                "ContainerCount": 0,
                "HostCount": 3,
                "Id": 1089101,
                "OwnerAccountName": "管****************t",
                "OwnerAppId": 260199972,
                "OwnerUin": "700002653567",
                "SuperNodeHostCount": 0
            }
        ],
        "RequestId": "83ed751a-aac3-4170-b3a6-ecaa6350df11"
    }
}
```

