**Example 1: 修改绑定成员邮箱**



Input: 

```
tccli organization UpdateOrganizationMemberEmailBind --cli-unfold-argument  \
    --MemberUin 700003426393 \
    --BindId 903 \
    --Email yuyan************om \
    --CountryCode 86 \
    --Phone 135******46 \
    --IsSyncReceiver True
```

Output: 
```
{
    "Response": {
        "RequestId": "d8b8a928-67a9-4943-9a62-94d7a61b0091"
    }
}
```

