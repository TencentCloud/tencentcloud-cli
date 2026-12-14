**Example 1: 查询事件订阅列表**



Input: 

```
tccli makers DescribeEventSubscriptions --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --PageNumber 1 \
    --PageSize 20 \
    --NotificationType webhook
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "SubscriptionList": [
            {
                "SubscriptionId": "128",
                "ZoneId": "zone-3******04hz8",
                "ProjectIds": [
                    "makers-a******zqqi"
                ],
                "EventTypes": [
                    "deployment.succeeded",
                    "deployment.failed"
                ],
                "NotificationType": "webhook",
                "TargetUrl": "https://hooks.example.com/makers",
                "IsActive": true,
                "CreatedAt": "2026-12-08T06:30:00.000Z",
                "UpdatedAt": "2026-12-08T06:30:00.000Z"
            }
        ],
        "RequestId": "192c2f22-5646-4c78-a2e1-e5d5d4ad8ccd"
    }
}
```

