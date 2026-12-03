**Example 1: DescribeEvaluationModelInfoList**



Input: 

```
tccli tione DescribeEvaluationModelInfoList --cli-unfold-argument  \
    --Mode BY_SUPPLIER \
    --Filters.0.Name my-model \
    --Filters.0.Negative False \
    --Filters.0.Fuzzy False \
    --Offset 0 \
    --Limit 1
```

Output: 
```
{
    "Response": {
        "TotalCount": 10,
        "SupplierList": [
            {
                "Name": "OpenAI",
                "URL": "http://www.abc.com",
                "PathSuffix": "/v1/chat/completions",
                "AuthorizationHTTPHeader": {
                    "Key": "Authorization",
                    "Value": "Bearer XXX"
                },
                "AdministratorList": [
                    {
                        "SubUin": "100042146752",
                        "SubUinName": "lihua"
                    }
                ],
                "ModelInfoList": [
                    {
                        "Name": "my-model",
                        "Version": "v1",
                        "GPUType": "H20",
                        "Description": "备注信息",
                        "ModelInfoId": "eval-mod1a2b3c4d",
                        "SupplierId": "eval-sup1a2b3c4d",
                        "Creator": {
                            "SubUin": "100042146752",
                            "SubUinName": "lihua"
                        },
                        "UpdateTime": "2026-07-01T14:28:11+08:00",
                        "CreateTime": "2026-07-01T14:28:11+08:00"
                    }
                ],
                "SupplierId": "eval-sup1a2b3c4d",
                "Creator": {
                    "SubUin": "100042146752",
                    "SubUinName": "lihua"
                },
                "UpdateTime": "2026-07-01T14:28:11+08:00",
                "CreateTime": "2026-07-01T14:28:11+08:00"
            }
        ],
        "ModelList": [],
        "GPUTypeHistoryList": [
            "H20",
            "A100"
        ],
        "RequestId": "5acfc768-9d16-4934-bfd1-959ff74a7b6f"
    }
}
```

