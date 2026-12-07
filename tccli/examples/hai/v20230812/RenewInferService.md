**Example 1: RenewInferService**



Input: 

```
tccli hai RenewInferService --cli-unfold-argument  \
    --ServiceId svc-6cd003da-d24d-487c-92dc-d31d0b8bc43a6cd003da-d24d-487c-92dc-d31d0b8bc43a \
    --ServiceChargePrepaid.Period 1 \
    --ServiceChargePrepaid.TimeUnit MONTH \
    --ServiceChargePrepaid.RenewFlag NOTIFY_AND_MANUAL_RENEW
```

Output: 
```
{
    "Response": {
        "ServiceId": "svc-6cd003da-d24d-487c-92dc-d31d0b8bc43a6cd003da-d24d-487c-92dc-d31d0b8bc43a",
        "DealName": "202601016cd003da-d24d-487c-92dc-d31d0b8bc43axx",
        "RequestId": "6cd003da-d24d-487c-92dc-d31d0b8bc43a"
    }
}
```

