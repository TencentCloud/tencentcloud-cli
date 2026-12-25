**Example 1: 修改参数配置v2**



Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayLLMParamRewritesV2 --cli-unfold-argument  \
    --GatewayId gateway-257f5817 \
    --ResourceType ModelAPI \
    --ResourceId a527bbe6fac844268f316d100ea9e609 \
    --Config.Schema v2 \
    --Config.Enabled True \
    --Config.Legacy False \
    --Config.RequestRules.0.Location reqBody \
    --Config.RequestRules.0.Conditions.0.Location reqBody \
    --Config.RequestRules.0.Conditions.0.Key keyA \
    --Config.RequestRules.0.Conditions.0.Operator eq \
    --Config.RequestRules.0.Conditions.0.ValueType string \
    --Config.RequestRules.0.Conditions.0.Value age \
    --Config.RequestRules.0.Actions.0.Operate add \
    --Config.RequestRules.0.Actions.0.Key keyb \
    --Config.RequestRules.0.Actions.0.Type string \
    --Config.RequestRules.0.Actions.0.Value 10
```

Output: 
```
{
    "Response": {
        "RequestId": "c7f81141-82aa-4815-8196-b4adfd2a9d05"
    }
}
```

