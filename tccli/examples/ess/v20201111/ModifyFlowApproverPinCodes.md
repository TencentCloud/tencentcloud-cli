**Example 1: 更新PinCode 失败**



Input: 

```
tccli ess ModifyFlowApproverPinCodes --cli-unfold-argument  \
    --Operator.UserId yDwfGUUckps8w16aUy083fBSBwGv1wHo \
    --FlowPinCodes.0.FlowId yDIErUUckp60mbb2U1UxPXthgxg32Dw5 \
    --FlowPinCodes.0.ApproverPinCodes.0.RecipientId yDIErUUckp60mbb8UxPXthgRX1V30mEA \
    --FlowPinCodes.0.ApproverPinCodes.0.PinCode da476db8e0bd0a160361ec19079bc5df53b8e35219d096386365dabd3c493825
```

Output: 
```
{
    "Response": {
        "FlowResults": [
            {
                "ApproverResults": [
                    {
                        "FailReason": "合同已处于终态(已签署、已拒签、已撤回、已过期等)，无法更新PIN码",
                        "RecipientId": "yDIErUUckp60mbb8UxPXthgRX1V30mEA",
                        "Success": false
                    }
                ],
                "FlowId": "yDIErUUckp60mbb2U1UxPXthgxg32Dw5",
                "ResultStatus": 2
            }
        ],
        "RequestId": "2016391f-2430-4cb5-988d-e36de955f110"
    }
}
```

**Example 2: 更新PInCode 成功**



Input: 

```
tccli ess ModifyFlowApproverPinCodes --cli-unfold-argument  \
    --Operator.UserId yDwfGUUckps8w16aUy083fBSBwGv1wHo \
    --FlowPinCodes.0.FlowId yDIETUUckp652vqlU1UxPXthgS96smFv \
    --FlowPinCodes.0.ApproverPinCodes.0.RecipientId yDIETUUckp652vq2UxPXthgyygiDGW78 \
    --FlowPinCodes.0.ApproverPinCodes.0.PinCode 5576f0a9a0c3c32ea2e3bc957ff331c45436e2567065cfd518eb9193b45ac008
```

Output: 
```
{
    "Response": {
        "FlowResults": [
            {
                "ApproverResults": [
                    {
                        "FailReason": "",
                        "RecipientId": "yDIETUUckp652vq2UxPXthgyygiDGW78",
                        "Success": true
                    }
                ],
                "FlowId": "yDIETUUckp652vqlU1UxPXthgS96smFv",
                "ResultStatus": 0
            }
        ],
        "RequestId": "286b26a8-707b-4c97-9377-ed775cd42c6e"
    }
}
```

