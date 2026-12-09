**Example 1: 文档版面解析**

文档版面解析，返回 OCRContent 的 type=parsing，document.data 为 markdown/json/xml 文本，document.result_url 为版面解析结果包（COS 签名链接，30 分钟有效）。此场景耗时较长，建议开启 Stream=true 以避免云网关 30 秒同步超时。

Input: 

```
tccli ocr ChatMultimodalOCR --cli-unfold-argument  \
    --Model youtu-vl-ocr \
    --Stream True \
    --Messages.0.Role user \
    --Messages.0.Contents.0.Type text \
    --Messages.0.Contents.0.Text 请解析文档版面，输出 markdown \
    --Messages.0.Contents.1.Type image_url \
    --Messages.0.Contents.1.ImageUrl.Url https://example.com/doc.jpg
```

Output: 
```
{
    "Response": {
        "RequestId": "ocr-20261110-aa001122bbcc",
        "Created": 1762300800,
        "Id": "ocr-20261110-aa001122bbcc",
        "Model": "youtu-vl-ocr",
        "Choices": [
            {
                "Index": 0,
                "FinishReason": "stop",
                "Message": {
                    "Role": "assistant",
                    "Content": "{\"type\":\"parsing\",\"document\":{\"format\":\"markdown\",\"data\":\"# 标题\\n正文...\",\"result_url\":\"https://cos...zip\"}}"
                }
            }
        ],
        "Usage": {
            "PromptTokens": 2048,
            "CompletionTokens": 512,
            "TotalTokens": 2560
        }
    }
}
```

**Example 2: 深度图像理解与推理**

深度图像理解与推理，返回 OCRContent 的 type=deepthink，answer 为模型的推理结论。

Input: 

```
tccli ocr ChatMultimodalOCR --cli-unfold-argument  \
    --Model youtu-vl-ocr \
    --Messages.0.Role user \
    --Messages.0.Contents.0.Type text \
    --Messages.0.Contents.0.Text 这张发票是否合法？请分析理由 \
    --Messages.0.Contents.1.Type image_url \
    --Messages.0.Contents.1.ImageUrl.Url https://example.com/invoice.jpg
```

Output: 
```
{
    "Response": {
        "RequestId": "ocr-20261110-cc998877eeff",
        "Created": 1762300800,
        "Id": "ocr-20261110-cc998877eeff",
        "Model": "youtu-vl-ocr",
        "Choices": [
            {
                "Index": 0,
                "FinishReason": "stop",
                "Message": {
                    "Role": "assistant",
                    "Content": "{\"type\":\"deepthink\",\"answer\":\"该发票的开票日期、金额、税率均符合国标，具备合法票据的全部要素...\"}"
                }
            }
        ],
        "Usage": {
            "PromptTokens": 1536,
            "CompletionTokens": 128,
            "TotalTokens": 1664
        }
    }
}
```

**Example 3: 结构化字段抽取（Base64 图）**

结构化信息抽取，返回 OCRContent 的 type=structured，fields 数组承载 Key/Value/Confidence。

Input: 

```
tccli ocr ChatMultimodalOCR --cli-unfold-argument  \
    --Model youtu-vl-ocr \
    --Messages.0.Role user \
    --Messages.0.Contents.0.Type text \
    --Messages.0.Contents.0.Text 抽取姓名、身份证号、地址 \
    --Messages.0.Contents.1.Type image_url \
    --Messages.0.Contents.1.ImageUrl.Url data:image/jpeg;base64,/9j/4AAQSkZJRg...
```

Output: 
```
{
    "Response": {
        "RequestId": "ocr-20261110-f93b5a7d2e18",
        "Created": 1762300800,
        "Id": "ocr-20261110-f93b5a7d2e18",
        "Model": "youtu-vl-ocr",
        "Choices": [
            {
                "Index": 0,
                "FinishReason": "stop",
                "Message": {
                    "Role": "assistant",
                    "Content": "{\"type\":\"structured\",\"fields\":[{\"key\":\"姓名\",\"value\":\"张三\"},{\"key\":\"身份证\",\"value\":\"4403...\"}]}"
                }
            }
        ],
        "Usage": {
            "PromptTokens": 1024,
            "CompletionTokens": 56,
            "TotalTokens": 1080
        }
    }
}
```

**Example 4: 通用文字识别（图 URL）**

通用高精度文字识别，返回 OCRContent 的 type=general，lines 数组承载每行文字与置信度。

Input: 

```
tccli ocr ChatMultimodalOCR --cli-unfold-argument  \
    --Model youtu-vl-ocr \
    --Messages.0.Role user \
    --Messages.0.Contents.0.Type text \
    --Messages.0.Contents.0.Text 请识别图中文字 \
    --Messages.0.Contents.1.Type image_url \
    --Messages.0.Contents.1.ImageUrl.Url https://example.com/id.jpg
```

Output: 
```
{
    "Response": {
        "RequestId": "ocr-20261110-abc123def456",
        "Created": 1762300800,
        "Id": "ocr-20261110-abc123def456",
        "Model": "youtu-vl-ocr",
        "Choices": [
            {
                "Index": 0,
                "FinishReason": "stop",
                "Message": {
                    "Role": "assistant",
                    "Content": "{\"type\":\"general\",\"lines\":[{\"text\":\"身份证号 123456...\"}]}"
                }
            }
        ],
        "Usage": {
            "PromptTokens": 1050,
            "CompletionTokens": 32,
            "TotalTokens": 1082
        }
    }
}
```

