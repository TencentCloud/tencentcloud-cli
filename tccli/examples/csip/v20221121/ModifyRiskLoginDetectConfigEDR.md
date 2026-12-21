**Example 1: 修改异常登陆配置**



Input: 

```
tccli csip ModifyRiskLoginDetectConfigEDR --cli-unfold-argument  \
    --OverseasIPEnable 1 \
    --OverseasIPLevel 1 \
    --UnusualAreaEnable 1 \
    --UnusualAreaLevel 1 \
    --OffWorkTimeEnable 1 \
    --OffWorkTimeLevel 1 \
    --WorkTimeStart 08:00 \
    --WorkTimeEnd 18:00 \
    --AutoLearnEnable 1 \
    --Scope 1 \
    --MemberId mem-tencent-e74488e0ba0cd8fe \
    --WorkDays 1,2,3,4,5
```

Output: 
```
{
    "Response": {
        "RequestId": "bdcc5b3f-7b38-4e65-beb8-b994d81e3fb0"
    }
}
```

