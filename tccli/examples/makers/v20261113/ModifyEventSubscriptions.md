**Example 1: 修改事件订阅**



Input: 

```
tccli makers ModifyEventSubscriptions --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --SubscriptionId 128 \
    --EventTypes deployment.succeeded deployment.failed deployment.promoted \
    --TargetUrl https://hooks.example.com/makers-v2 \
    --IsActive True
```

Output: 
```
{
    "Response": {
        "SubscriptionId": "128",
        "RequestId": "192c2f22-5646-4c78-a2e1-e5d5d4ad8ccd"
    }
}
```

