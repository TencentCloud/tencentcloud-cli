**Example 1: 查询MAG示例**



Input: 

```
tccli cngw DescribeAIGWMAG --cli-unfold-argument  \
    --GatewayId gateway-9a766f25 \
    --MagId mag-ba1a8bd0bada106d
```

Output: 
```
{
    "Response": {
        "Result": {
            "MagInfo": {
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
        },
        "RequestId": "558a2dd7-86ec-4746-98f3-29e5c16f5eef"
    }
}
```

