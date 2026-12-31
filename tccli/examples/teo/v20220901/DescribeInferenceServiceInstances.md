**Example 1: 查询推理服务指定状态的实例列表。**



Input: 

```
tccli teo DescribeInferenceServiceInstances --cli-unfold-argument  \
    --ZoneId zone-3w4******yv9 \
    --ServiceId inf-p9o******pha \
    --Filters.0.Name Status \
    --Filters.0.Values Running \
    --SortBy CreateTime \
    --SortOrder Desc \
    --Limit 10
```

Output: 
```
{
    "Response": {
        "Instances": [
            {
                "CreateTime": "2026-11-01T12:01:00Z",
                "InstanceId": "01b8614c************f23068b299703f5754",
                "Status": "Running"
            }
        ],
        "TotalCount": 1,
        "RequestId": "d60f25a5-aabe-463a-a765-e935e99af0d8"
    }
}
```

