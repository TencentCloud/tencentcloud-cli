**Example 1: 规则组内规则快速排序**



Input: 

```
tccli fwm ModifySecurityGroupRuleSequence --cli-unfold-argument  \
    --Sequences.0.OrderIndex 2 \
    --Sequences.0.NewOrderIndex 1 \
    --Sequences.1.OrderIndex 4 \
    --Sequences.1.NewOrderIndex 2 \
    --Sequences.2.OrderIndex 1 \
    --Sequences.2.NewOrderIndex 4 \
    --GroupId fwmrg-5gxybcnr
```

Output: 
```
{
    "Response": {
        "RequestId": "19ef787f-7db9-4d25-8025-de3177dc3d72"
    }
}
```

