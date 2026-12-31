**Example 1: 邀请联盟成员加入通道**



Input: 

```
tccli tbaas InviteConsortiumMemberJoinFabricChannel --cli-unfold-argument  \
    --ClusterId fabric-abdcefghs \
    --ChannelId 1 \
    --ConsortiumMemberAppId * \
    --LimitOrdererCount 1
```

Output: 
```
{
    "Response": {
        "EventId": "1",
        "RequestId": "50533882-ef90-488b-8e20-00783c3c7a37"
    }
}
```

