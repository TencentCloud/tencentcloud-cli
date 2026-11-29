**Example 1: 删除计算资源**



Input: 

```
tccli databuddy DeleteCompute --cli-unfold-argument  \
    --WorkspaceId ws-001 \
    --ComputeResourceId res-001 \
    --ForceDelete False
```

Output: 
```
{
    "Response": {
        "Data": {
            "Status": true,
            "HasRunningTasks": false
        },
        "RequestId": "d28b4aa5-262a-4fb3-87d8-87c036b6341a"
    }
}
```

