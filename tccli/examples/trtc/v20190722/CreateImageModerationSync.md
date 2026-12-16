**Example 1: 图片内容理解同步接口**



Input: 

```
tccli trtc CreateImageModerationSync --cli-unfold-argument  \
    --Sdkappid 1400706048 \
    --BizType 3_1_2_1400706048 \
    --DataId 132werqwerwqerwe \
    --FileUrl https://open-test-1256845520.cos.ap-chengdu.myqcloud.com/clipboard_20261215_113127.png
```

Output: 
```
{
    "Response": {
        "CheckDetail": [
            {
                "Desc": "违禁-烟相关",
                "Keywords": [],
                "Label": "Illegal",
                "LibName": "",
                "Scene": "",
                "Score": 90,
                "Severity": 0,
                "SeverityDesc": "",
                "SubLabel": "illegal_img_tobacco",
                "Suggest": 2
            }
        ],
        "DataId": "132werqwerwqerwe",
        "FileName": "",
        "Image": "https://open-test-1256845520.cos.ap-chengdu.myqcloud.com/clipboard_20261215_113127.png",
        "ImageOcr": "",
        "Label": "Polity",
        "MediaType": 2,
        "Rate": 81,
        "SubLabel": "politics_img_national_leader",
        "Suggest": 2,
        "TaskId": "650584411837832899",
        "RequestId": "ef5c27ae-4922-4a3a-82cf-f729f2ed6f9f"
    }
}
```

