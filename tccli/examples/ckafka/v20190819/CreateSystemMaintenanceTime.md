**Example 1: 创建系统维护时间**

创建系统维护时间

Input: 

```
tccli ckafka CreateSystemMaintenanceTime --cli-unfold-argument  \
    --InstanceId ckafka-******** \
    --Duration 1 \
    --Week 1 \
    --StartTime 2026-09-01 20:00:00
```

Output: 
```
{
    "Response": {
        "Result": {
            "Data": null,
            "ReturnCode": "0",
            "ReturnMessage": "SUCCESS"
        },
        "RequestId": "60788552-0f73-4791-9d7e-96d6ccda732c"
    }
}
```

