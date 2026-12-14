**Example 1: 创建事件订阅**



Input: 

```
tccli makers CreateEventSubscriptions --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --ProjectIds makers-a******zqqi \
    --EventTypes deployment.succeeded deployment.failed \
    --NotificationType webhook \
    --TargetUrl https://hooks.example.com/makers \
    --IsActive True
```

Output: 
```
{
    "Response": {
        "SubscriptionId": "128",
        "WebhookToken": "a3f9c2******8e1d",
        "RequestId": "192c2f22-5646-4c78-a2e1-e5d5d4ad8ccd"
    }
}
```

