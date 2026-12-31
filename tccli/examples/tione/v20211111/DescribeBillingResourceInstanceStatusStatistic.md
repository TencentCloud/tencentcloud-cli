**Example 1: 查询资源组节点状态统计**



Input: 

```
tccli tione DescribeBillingResourceInstanceStatusStatistic --cli-unfold-argument  \
    --ResourceGroupId rsg-d14cb52a
```

Output: 
```
{
    "Response": {
        "InstanceStatusSet": [
            {
                "Count": 1,
                "InstanceStatus": "RUNNING"
            }
        ],
        "ResourceGroupName": "rsg-d14cb52a",
        "RequestId": "e6a43646-ef0c-8f7b-dcf1-76ac0fa4d98a"
    }
}
```

