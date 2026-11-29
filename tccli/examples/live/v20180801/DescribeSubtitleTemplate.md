**Example 1: 示例**

示例

Input: 

```
tccli live DescribeSubtitleTemplate --cli-unfold-argument  \
    --TemplateId 27
```

Output: 
```
{
    "Response": {
        "RequestId": "8382bd63-a7fa-44b4-9d7e-ca3cc1e3c887",
        "SubtitleTemplate": {
            "BackgroundBoxColor": 0,
            "BackgroundBoxAlpha": 20,
            "Description": "中文转英文",
            "DisplayBackgroundBox": 3,
            "Font": "simhei.ttf",
            "FontColor": "44288",
            "MaxLines": 2,
            "MaxWordsPerLine": 20,
            "PreviewContent": "直播字幕功能",
            "PreviewWindowHeight": 1920,
            "PreviewWindowWidth": 1920,
            "SourceLanguage": "en",
            "TargetLanguage": [
                "zh",
                "en"
            ],
            "TemplateId": 27,
            "TemplateName": "subtitlechs2eng",
            "XPositionPercent": 30,
            "YPositionPercent": 20
        }
    }
}
```

