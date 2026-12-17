**Example 1: 添加组织成员邮箱**



Input: 

```
tccli organization AddOrganizationMemberEmail --cli-unfold-argument  \
    --MemberUin 700003426393 \
    --Email yuyang*********3.com \
    --CountryCode 86 \
    --Phone 187******36 \
    --IsSyncReceiver True
```

Output: 
```
{
    "Response": {
        "BindId": 903,
        "RequestId": "d31b89e3-4762-4893-801d-13804fc545f4"
    }
}
```

