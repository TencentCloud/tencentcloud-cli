**Example 1: 查询本地镜像关联集群信息**



Input: 

```
tccli csip DescribeLocalImageAssociatedClusterList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --Id 1089008 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "ClusterList": [
            {
                "ClusterCaMd5": "6c3967fcdabc3697ca38dec1c24bfc07",
                "ClusterId": "cls-p7x5kfz2",
                "ClusterName": "t1",
                "ClusterStatus": "Running",
                "ClusterType": "TKE_MANAGED_CLUSTER",
                "OwnerAccountName": "管****************t",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******"
            }
        ],
        "TotalCount": 1,
        "RequestId": "69076971-2b0b-4b9f-b40d-b5f8eac3944d"
    }
}
```

