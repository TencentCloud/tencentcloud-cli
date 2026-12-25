**Example 1: 更新签署人PinCode成功**



Input: 

```
tccli essbasic ModifyFlowApproverPinCodes --cli-unfold-argument  \
    --Agent.AppId yDwFoUUckpsomwx1UyhWGhIR2RkhOjw2 \
    --Agent.ProxyOrganizationOpenId ess_open_organization_1 \
    --Agent.ProxyOperator.OpenId kevinlcheng \
    --FlowPinCodes.0.FlowId yDIETUUckp652aftU1UxBXwKPv7Gp204 \
    --FlowPinCodes.0.ApproverPinCodes.0.RecipientId yDIETUUckp652af3UxBXwKPlV4GxQG3n \
    --FlowPinCodes.0.ApproverPinCodes.0.PinCode c0a482d27863f4ea5427702795592908cc1af5c2512d5c4e54ae55a883b300eb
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
                        "RecipientId": "yDIETUUckp652af3UxBXwKPlV4GxQG3n",
                        "Success": true
                    }
                ],
                "FlowId": "yDIETUUckp652aftU1UxBXwKPv7Gp204",
                "ResultStatus": 0
            }
        ],
        "RequestId": "b233b250-c74e-4e97-9991-93e563514dc8"
    }
}
```

**Example 2: 更新签署人PinCode 失败**



Input: 

```
tccli essbasic ModifyFlowApproverPinCodes --cli-unfold-argument  \
    --Agent.AppId yDwFoUUckpsomwx1UyhWGhIR2RkhOjw2 \
    --Agent.ProxyOrganizationOpenId ess_open_organization_1 \
    --Agent.ProxyOperator.OpenId kevinlcheng \
    --FlowPinCodes.0.FlowId yDIETUUckp652aftU1UxBXwKPv7Gp204 \
    --FlowPinCodes.0.ApproverPinCodes.0.RecipientId yDIETUUckp652af3UxBXwKPlV4GxQG3n \
    --FlowPinCodes.0.ApproverPinCodes.0.PinCode c0a482d27863f4ea5427702795592908cc1af5c2512d5c4e54ae55a883b300eb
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
                        "RecipientId": "yDIETUUckp652af3UxBXwKPlV4GxQG3n",
                        "Success": false
                    }
                ],
                "FlowId": "yDIETUUckp652aftU1UxBXwKPv7Gp204",
                "ResultStatus": 2
            }
        ],
        "RequestId": "8f26f863-e27a-4f6e-b61e-b19b86509ca4"
    }
}
```

