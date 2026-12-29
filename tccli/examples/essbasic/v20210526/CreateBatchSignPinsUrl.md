**Example 1: 创建批量设置员工pin码链接**



Input: 

```
tccli essbasic CreateBatchSignPinsUrl --cli-unfold-argument  \
    --Agent.AppId yDwFoUUckpsomwx1UyhWGhIR2RkhOjw2 \
    --Agent.ProxyOrganizationOpenId ess_*****************_1 \
    --Agent.ProxyOperator.OpenId z********e \
    --UserInfo.Name 叶** \
    --UserInfo.Mobile 15*******90 \
    --UserInfo.IdCardNumber 44**************1X \
    --OrganizationOpenIds ess_*****************_1
```

Output: 
```
{
    "Response": {
        "ExpireTime": 1798686684,
        "OperateLongUrl": "https://res.ess.tencent.cn/cdn/h5-activity-dev/jump-mp.html?to=EMPLOYEE_BATCH_PIN_SETUP&dataToken=yDI**************************XVn",
        "OperateShortUrl": "https://test.essurl.cn/V********H",
        "RequestId": "0e873996-468d-4117-a744-ac61e93c83ab"
    }
}
```

