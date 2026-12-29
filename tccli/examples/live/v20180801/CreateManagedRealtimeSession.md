**Example 1: 托管实时会话**



Input: 

```
tccli live CreateManagedRealtimeSession --cli-unfold-argument  \
    --ChannelId live_avatar_s3_test \
    --ImageUrl https://wsh-test-1303333058.cos.ap-guangzhou.myqcloud.com/ai_room/avatar_female.png \
    --Persona 你是一个带货的甜美主播 \
    --IdleMotionEnabled ture \
    --Resolution 1080p \
    --RtmpUrls rtmp://*************.myqcloud.com/live/live_editing_s3_test?txSecret=********************************&txTime=********
```

Output: 
```
{
    "Response": {
        "ChannelId": "live_avatar_s3_test",
        "LiveId": "1033529483719614464",
        "Rtc": {
            "AppId": "4f495dcd-d225-49d5-8b54-31d7ed6c3321",
            "ChannelId": "live-user-1033529483719614464",
            "Provider": "artc",
            "Token": "eyJhcHBpZCI6IjRmNDk1ZGNkLWQyMjUtNDlkNS04YjU0LTMxZDdlZDZjMzMyMSIsImNoYW5uZWxpZCI6ImxpdmUtdXNlci0xMDMzNTI5NDgzNzE5NjE0NDY0Iiwibm9uY2UiOiIiLCJ0aW1lc3RhbXAiOjE3OTgxNzExNDYsInRva2VuIjoiNTdjZDJhOWIwNDM1YmZkMGJkY2U1Y2Q4ZjUxNzkyYWZmYjQ4Y2EyZDZjMGJmZmNjNTI5MzlhZmE3MTcyY2E3MiIsInVzZXJpZCI6ImxpdmUtdXNlci04OTMzMjMzMzg2ODI3NDg5MjgtMTAzMzUyOTQ4MzcxOTYxNDQ2NCJ9",
            "TokenExpireAt": "1798171146",
            "UserId": "live-user-893323338682748928-1033529483719614464"
        },
        "Status": "waiting",
        "RequestId": "9db18001-4034-4565-8531-2ae190838cb4"
    }
}
```

