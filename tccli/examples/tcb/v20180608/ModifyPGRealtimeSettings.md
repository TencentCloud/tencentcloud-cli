**Example 1: 更新最大并发用户数**



Input: 

```
tccli tcb ModifyPGRealtimeSettings --cli-unfold-argument  \
    --EnvId pg-d5gmaku8f4e2dab50 \
    --MaxConcurrentUsers 50002
```

Output: 
```
{
    "Response": {
        "RequestId": "3eedbbe7-1def-4f10-9799-5d982169f86c"
    }
}
```

**Example 2: 启用 Realtime**



Input: 

```
tccli tcb ModifyPGRealtimeSettings --cli-unfold-argument  \
    --EnvId pg-d5gmaku8f4e2dab50 \
    --Suspend False
```

Output: 
```
{
    "Response": {
        "RequestId": "b2621d21-c57f-4aa0-af38-c0e08a008db6"
    }
}
```

