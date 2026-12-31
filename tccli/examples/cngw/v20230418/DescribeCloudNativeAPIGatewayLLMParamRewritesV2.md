**Example 1: 查询参数配置v2**



Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayLLMParamRewritesV2 --cli-unfold-argument  \
    --GatewayId gateway-257f5817 \
    --ResourceType ModelAPI \
    --ResourceId a527bbe6fac844268f316d100ea9e609
```

Output: 
```
{
    "Response": {
        "Result": {
            "Enabled": true,
            "RequestRules": [
                {
                    "Actions": [
                        {
                            "Key": "keyb",
                            "Operate": "add",
                            "Type": "string",
                            "Value": "10"
                        }
                    ],
                    "Conditions": [
                        {
                            "Key": "keyA",
                            "Location": "reqBody",
                            "Operator": "eq",
                            "Value": "age",
                            "ValueType": "string"
                        }
                    ],
                    "Location": "reqBody"
                }
            ],
            "Schema": "v2"
        },
        "RequestId": "d8349a7f-cb87-4caf-9e07-4943df056355"
    }
}
```

