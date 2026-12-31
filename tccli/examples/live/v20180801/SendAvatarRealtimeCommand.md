**Example 1: 切换形象**



Input: 

```
tccli live SendAvatarRealtimeCommand --cli-unfold-argument  \
    --ChannelId *******_avatar_test \
    --ImageUrl https://*s******-**************.a*-**a*******myqcloud.com/%E7%A7%80%E5%9C%BA%E5%B1%95%E7%A4%BA/live_avatar_show.png \
    --Command switch_avatar \
    --SwitchOnReady true \
    --SwitchVideos https://************************************.myqcloud.com/%E6%95%B0%E5%AD%97%E4%BA%BA%E6%B5%8B%E8%AF%95/Temporary_script_3s_reference_video.mp4
```

Output: 
```
{
    "Response": {
        "ChannelId": "*******_avatar_test",
        "Command": "SwitchAvatar",
        "LiveId": "1031850097501016064",
        "OperationId": "7f9fd837a4d84ae58b74220f75034620",
        "Status": "pending",
        "RequestId": "6883f7bb-fe10-4235-abe5-ddc5b9c91fb2"
    }
}
```

