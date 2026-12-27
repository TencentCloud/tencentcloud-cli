**Example 1: 禁用 DB Custom 集群中的 PodProtector 组件**



Input: 

```
tccli dbdc ModifyDBCustomClusterAddon --cli-unfold-argument  \
    --ClusterId dbcc-nrd9rncx \
    --AddonName PodProtector \
    --Enabled False
```

Output: 
```
{
    "Response": {
        "TaskId": 588,
        "RequestId": "64854599-a054-46ab-a11a-5c85f917aaf0"
    }
}
```

**Example 2: 修改 DB Custom 集群中 PodProtector 组件的配置**



Input: 

```
tccli dbdc ModifyDBCustomClusterAddon --cli-unfold-argument  \
    --ClusterId dbcc-nrd9rncx \
    --AddonName PodProtector \
    --AddonConfig {"Rules":[{"Priority":1,"Action":"PROTECT","Namespace":"mysql"},{"Priority":2,"Action":"UNPROTECT","Labels":[{"Key":"protect","Value":"false"}],"LabelOperator":"AND"}]}
```

Output: 
```
{
    "Response": {
        "TaskId": 587,
        "RequestId": "a925b222-3c89-4cdd-b1af-33a23d3d270f"
    }
}
```

