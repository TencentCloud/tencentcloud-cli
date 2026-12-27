**Example 1: 查询 DB Custom 集群的组件列表**



Input: 

```
tccli dbdc DescribeDBCustomClusterAddons --cli-unfold-argument  \
    --ClusterId dbcc-nrd9rncx
```

Output: 
```
{
    "Response": {
        "AddonSet": [
            {
                "AddonName": "PodProtector",
                "Applied": true,
                "Description": "在 K8s 准入层拦截对业务 Pod 的误删除/误驱逐操作，避免因人为误操作或外部组件 Bug 导致的实例不可用。",
                "DisplayName": "防删组件",
                "Enabled": true,
                "Version": "v1.0.0"
            }
        ],
        "RequestId": "6f6a71f5-811f-4557-8cd2-d71ccecd00a2"
    }
}
```

