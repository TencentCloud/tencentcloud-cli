**Example 1: 带有PublishCdnUrl测试用例**



Input: 

```
tccli live CreateAvatarEditingLive --cli-unfold-argument  \
    --ChannelId *******_editing_test \
    --ImageUrl https://************************************.myqcloud.com/change/2%E6%B1%89%E6%9C%8D.png \
    --EditingType virtual_tryon \
    --PublishCdnUrl rtmp://*************.myqcloud.com/live/*******_editing_test1?txSecret=********************************&txTime=********
```

Output: 
```
{
    "Response": {
        "ChannelId": "*******_editing_test",
        "LiveId": "1027369565031514112",
        "RelayTaskId": "****r***s*********9EpAkYLSOgJm4f********************FOpOYkgdM****kI********************CulnMbgA.",
        "Status": "waiting",
        "RequestId": "e2a6f4a7-9b78-43f6-b341-68eb9e365422"
    }
}
```

**Example 2: 不带PublishCdnUrl测试用例**



Input: 

```
tccli live CreateAvatarEditingLive --cli-unfold-argument  \
    --ChannelId *******_editing_test_2 \
    --ImageUrl https://************************************.myqcloud.com/change/2%E6%B1%89%E6%9C%8D.png \
    --EditingType virtual_tryon
```

Output: 
```
{
    "Response": {
        "ChannelId": "*******_editing_test_2",
        "LiveId": "1008224608114978816",
        "Status": "waiting",
        "RequestId": "0c104bce-d2f4-4363-b463-cf46fab5519e"
    }
}
```

