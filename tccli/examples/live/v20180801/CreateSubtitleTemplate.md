**Example 1: 示例**

示例

Input: 

```
tccli live CreateSubtitleTemplate --cli-unfold-argument  \
    --SubtitleTemplate.TemplateName subtitlechs2chs \
    --SubtitleTemplate.Description 中文转中文 \
    --SubtitleTemplate.Font simhei.ttf \
    --SubtitleTemplate.FontColor 44299 \
    --SubtitleTemplate.XPositionPercent 20 \
    --SubtitleTemplate.YPositionPercent 20 \
    --SubtitleTemplate.MaxLines 20 \
    --SubtitleTemplate.MaxWordsPerLine 20 \
    --SubtitleTemplate.PreviewContent 直播字幕 \
    --SubtitleTemplate.PreviewWindowWidth 20 \
    --SubtitleTemplate.PreviewWindowHeight 20 \
    --SubtitleTemplate.BackgroundBoxColor 111 \
    --SubtitleTemplate.BackgroundBoxAlpha 111 \
    --SubtitleTemplate.SourceLanguage zh \
    --SubtitleTemplate.TargetLanguage ch zh
```

Output: 
```
{
    "Response": {
        "RequestId": "b135fef2-22ef-4c85-bf90-4b86e33b5474",
        "TemplateId": 29
    }
}
```

