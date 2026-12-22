**Example 1: InviteExternalMemberJoinFabricChannel**

InviteExternalMemberJoinFabricChannel

Input: 

```
tccli tbaas InviteExternalMemberJoinFabricChannel --cli-unfold-argument  \
    --ClusterId fabric-abdcefghs \
    --ChannelId 0 \
    --ExternalBaaSId 1 \
    --ExternalMemberAppId * \
    --LimitOrdererCount 0
```

Output: 
```
{
    "Response": {
        "EventId": 4221,
        "RequestId": "84525365-ce82-42dc-9f58-830fbe506d20"
    }
}
```

