**Example 1: 创建托管实时编辑**



Input: 

```
tccli live CreateManagedEditingLive --cli-unfold-argument  \
    --ChannelId vidu_managed_artc_test \
    --ImageUrl https://wsh-test-1303333058.cos.ap-guangzhou.myqcloud.com/change/4.png \
    --EditingType virtual_tryon \
    --RtmpUrls rtmp://**************myqcloud.com/live/*******_editing_test?txSecr**=********************************&txTime=******** \
    --Images https://*********1303**3********a***********.myqcloud.com/change/4.png
```

Output: 
```
{
    "Response": {
        "ChannelId": "vidu_managed_artc_test",
        "LiveId": "1029894253708328960",
        "Model": "vidu-s2",
        "RenderUid": "live-video-push-893323338682748928-1029894253708328960",
        "Rtc": {
            "AppId": "4f495dcd-d225-49d5-8b54-31d7ed6c3321",
            "ChannelId": "live-user-1029894253708328960",
            "Provider": "artc",
            "Token": "eyJh*******************kLWQyMjUtNDlkNS04YjU0LTMxZDdl*****zMyMSIsImNoYW5uZWxpZCI6Imxpd**tdXNlci0xMDI5ODk0MjUzNzA4MzI4O****i*i**9*Y*U*************c3RhbXAiOjE3OTcyMjU4MzksInRva2VuIjoiMmUzODJiMDlmNzExMDk1MmE3OTY1ZWJmNGIwMGEwZmE0ZjMwOTgwN**5*W**N*******************YzRiMSIsInVzZXJpZCI6ImxpdmUtdXNlci04OTMz*j*zMzg2OD****g5Mjg********************yODk*****",
            "TokenExpireAt": "1797225839",
            "UserId": "live-user-893323338682748928-1029894253708328960"
        },
        "Status": "waiting",
        "RequestId": "7fd79c44-4d90-436a-b384-44d9457cde00"
    }
}
```

**Example 2: V-avatar-s3测试用例**



Input: 

```
tccli live CreateManagedEditingLive --cli-unfold-argument  \
    --ChannelId live_editing_s3_test \
    --Model V-avatar-s3 \
    --Prompt 替换视频中人物身上的衣服,动作背景保持不变 \
    --Images https://************************************.myqcloud.com/change/4.png \
    --Enhance True \
    --Resolution 1080p
```

Output: 
```
{
    "Response": {
        "ChannelId": "live_editing_s3_test",
        "LiveId": "1035053881471545344",
        "RenderUid": "live-video-push-893323338682748928-1035053881471545344",
        "Rtc": {
            "AppId": "4f495dcd-d225-49d5-8b54-31d7ed6c3321",
            "ChannelId": "live-user-1035053881471545344",
            "Provider": "artc",
            "Token": "*********CI6*************************************************SI*****************Imx****td***********************NTQ1*******************************************************************************************************************************************yYmJjYTNhMiIsInVzZXJpZCI6ImxpdmUtdXNlci04OTMzMjMzMzg2ODI3NDg5MjgtMTAzNTA1Mzg4MTQ3MTU0NTM0NCJ9",
            "TokenExpireAt": "1798462590",
            "UserId": "live-user-893323338682748928-1035053881471545344"
        },
        "Status": "waiting",
        "RequestId": "74f399f0-d2ea-4013-811f-7dcb21a1aa53"
    }
}
```

