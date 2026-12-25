**Example 1: InviteConsortiumMember**



Input: 

```
tccli tbaas InviteConsortiumMember --cli-unfold-argument  \
    --Module consortium_mng \
    --Operation consortium_member_invite \
    --MemberName tencent123 \
    --MemberUin 257*2 \
    --PhoneNumber * \
    --Email test@qq.com \
    --Notes test1 \
    --InviteReason test1 \
    --ConsortiumId 10 \
    --MemberAppId 251006112
```

Output: 
```
{
    "Response": {
        "RequestId": "08653cdb-55cb-45d0-a70f-33c834e30381"
    }
}
```

