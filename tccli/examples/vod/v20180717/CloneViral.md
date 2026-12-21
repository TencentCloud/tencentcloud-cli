**Example 1: 生成脚本级爆款复刻。**



Input: 

```
tccli vod CloneViral --cli-unfold-argument  \
    --SubAppId 250000002 \
    --FileInfos.0.Type Url \
    --FileInfos.0.Url https://1500013788.vod2.myqcloud.com/6cab4d43vodcq1500013788/*d**5*****************70359/f0.mp4 \
    --Product.Description all optional defaults with url inputs \
    --Product.Images.0.Type Url \
    --Product.Images.0.Url https://1500013788.vod2.myqcloud.com/6cab4d43vodcq1500013788/*******************49849592/f0.png \
    --Content.UserPrompt 商品展示短视频 \
    --Content.Language en \
    --Content.Market north_america \
    --Content.FissionLevel medium \
    --Persona.Gender female \
    --Persona.Age youth \
    --Persona.Ethnicity asian \
    --Persona.BodyType standard \
    --Persona.Images.0.Type Url \
    --Persona.Images.0.Url https://1500013788.vod2.myqcloud.com/6cab4d43vodcq1500013788/**********************04073/a2qURISOJfQA.png \
    --SessionId clone-viral******************** \
    --SessionContext clone-viral****************** \
    --ExtInfo *********
```

Output: 
```
{
    "Response": {
        "TaskId": "25****502-CloneViral-********fa87a5a7d43e0e321cfa1ad4t",
        "RequestId": "e37c1915-c919-427b-aa49-ee414ef7717f"
    }
}
```

