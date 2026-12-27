**Example 1: 查询 DB Custom 集群支持的组件列表**



Input: 

```
tccli dbdc DescribeDBCustomAddons --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "AddonSet": [
            {
                "AddonName": "PodProtector",
                "DefaultEnabled": true,
                "Description": "在 K8s 准入层拦截对业务 Pod 的误删除/误驱逐操作，避免因人为误操作或外部组件 Bug 导致的实例不可用。",
                "DisplayName": "防删组件",
                "Version": "v1.0.0"
            }
        ],
        "RequestId": "9233769e-d6ce-486d-aa22-416f70b4b45e"
    }
}
```

