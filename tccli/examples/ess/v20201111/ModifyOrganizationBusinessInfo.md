**Example 1: 变更法人信息**



Input: 

```
tccli ess ModifyOrganizationBusinessInfo --cli-unfold-argument  \
    --Operator.UserId yDwf3UUckp****ypUEfH3DjwIpMfa0uw \
    --BizLicenseResourceId yDIE2UUckp6l*******RDd2RKx8vNKTJ \
    --LegalName 张** \
    --NewLegalMobile 182******** \
    --SubOrganizationId yDIEbU*ck*6*u**s*******yoQ6ZAWmu \
    --SubAdminUserId yDIEbUUck*6**b8**xz*****uHolrH1p
```

Output: 
```
{
    "Response": {
        "ChannelFlowIds": [],
        "ErrorCode": 0,
        "ErrorMessage": "",
        "FlowIds": [],
        "UnfinishedCount": 0,
        "RequestId": "edd2830f-3367-4d17-91a1-fd38550e80ba"
    }
}
```

