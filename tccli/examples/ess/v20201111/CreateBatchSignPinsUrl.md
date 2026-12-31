**Example 1: 创建批量设置员工pin码链接**



Input: 

```
tccli ess CreateBatchSignPinsUrl --cli-unfold-argument  \
    --Operator.UserId yDCH5UUckpax3h9wUxHw4XzSpBev1wRg \
    --UserInfo.Name 叶** \
    --UserInfo.Mobile 15*******90 \
    --UserInfo.IdCardNumber 44**************1X \
    --OrganizationIds yDw**************************ixm
```

Output: 
```
{
    "Response": {
        "ExpireTime": 1798683183,
        "OperateLongUrl": "https://res.ess.tencent.cn/cdn/h5-activity-dev/jump-mp.html?to=EMPLOYEE_BATCH_PIN_SETUP&dataToken=yD***************************h1H",
        "OperateShortUrl": "https://test.essurl.cn/ES******x0",
        "RequestId": "84bea223-7563-4891-85de-a283e891c4ff"
    }
}
```

