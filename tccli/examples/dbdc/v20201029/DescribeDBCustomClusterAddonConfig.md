**Example 1: 查询 DB Custom 集群中 PodProtector 组件的配置**



Input: 

```
tccli dbdc DescribeDBCustomClusterAddonConfig --cli-unfold-argument  \
    --ClusterId dbcc-nrd9rncx \
    --AddonName PodProtector
```

Output: 
```
{
    "Response": {
        "AddonConfig": "{\"Rules\":[{\"Priority\":1,\"Action\":\"PROTECT\",\"Namespace\":\"mysql\"},{\"Priority\":2,\"Action\":\"UNPROTECT\",\"Labels\":[{\"Key\":\"protect\",\"Value\":\"false\"}],\"LabelOperator\":\"AND\"}]}",
        "AddonName": "PodProtector",
        "Applied": true,
        "Enabled": true,
        "Version": "v1.0.0",
        "RequestId": "dd5e1585-08b3-4393-a03b-64b7177f567e"
    }
}
```

