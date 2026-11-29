**Example 1: 示例**

示例

Input: 

```
tccli live DescribeSubtitleTemplates --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "RequestId": "40514242-0866-45a7-9249-832fec88fdd3",
        "SubtitleTemplates": [
            {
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
            },
            {
                "BackgroundBoxColor": 9846591,
                "BackgroundBoxAlpha": 20,
                "Description": "中文转中文",
                "DisplayBackgroundBox": 3,
                "Font": "simhei.ttf",
                "FontColor": "44288",
                "MaxLines": 2,
                "MaxWordsPerLine": 30,
                "PreviewContent": "直播字幕功能",
                "PreviewWindowHeight": 30,
                "PreviewWindowWidth": 20,
                "SourceLanguage": "zh",
                "TargetLanguage": [
                    "zh",
                    "en"
                ],
                "TemplateId": 28,
                "TemplateName": "subtitlechs2chs",
                "XPositionPercent": 20,
                "YPositionPercent": 30
            }
        ]
    }
}
```

