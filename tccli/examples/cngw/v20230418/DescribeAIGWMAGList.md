**Example 1: 查询MAG列表示例**



Input: 

```
tccli cngw DescribeAIGWMAGList --cli-unfold-argument  \
    --GatewayId gateway-9a766f25 \
    --Limit 10 \
    --Offset 0
```

Output: 
```
{
    "Response": {
        "Result": {
            "MagList": [
                {
                    "CreatedAt": "2026-08-02T16:38:53+08:00",
                    "Description": "Claude 模型访问组",
                    "MagId": "mag-ba1a8bd0bada106d",
                    "ModelCount": 2,
                    "ModelNames": [
                        "claude-haiku-4-5"
                    ],
                    "Name": "claude-mag",
                    "ReferencedByCount": 0,
                    "UpdatedAt": "2026-08-02T16:38:53+08:00"
                }
            ],
            "TotalCount": 1
        },
        "RequestId": "1349390d-1626-491e-a114-93e15ae4f73f"
    }
}
```

