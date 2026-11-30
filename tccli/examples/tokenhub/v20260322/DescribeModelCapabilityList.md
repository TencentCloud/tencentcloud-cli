**Example 1: DescribeModelCapabilityList**

DescribeModelCapabilityList

Input: 

```
tccli tokenhub DescribeModelCapabilityList --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "CapabilitySet": [
            {
                "CapabilityName": "Experience",
                "CapabilityValue": "true",
                "Description": "模型是否支持在线体验",
                "DisplayName": "模型体验"
            },
            {
                "CapabilityName": "DeepThink",
                "CapabilityValue": "true",
                "Description": "模型是否支持深度思考",
                "DisplayName": "深度思考"
            },
            {
                "CapabilityName": "ThinkTypeNonSwitchable",
                "CapabilityValue": "true",
                "Description": "模型深度思考为不可切换模式",
                "DisplayName": "不可切换"
            },
            {
                "CapabilityName": "ThinkTypeSwitchable",
                "CapabilityValue": "true",
                "Description": "模型深度思考为可切换模式",
                "DisplayName": "可切换"
            },
            {
                "CapabilityName": "FunctionCall",
                "CapabilityValue": "true",
                "Description": "模型是否支持函数调用",
                "DisplayName": "函数调用"
            },
            {
                "CapabilityName": "StructOutput",
                "CapabilityValue": "true",
                "Description": "模型是否支持结构化输出",
                "DisplayName": "结构化输出"
            },
            {
                "CapabilityName": "Cache",
                "CapabilityValue": "true",
                "Description": "模型是否支持缓存",
                "DisplayName": "cache缓存"
            },
            {
                "CapabilityName": "WebSearch",
                "CapabilityValue": "true",
                "Description": "模型是否支持网络搜索",
                "DisplayName": "网络搜索"
            },
            {
                "CapabilityName": "RolePlay",
                "CapabilityValue": "true",
                "Description": "模型是否支持角色扮演",
                "DisplayName": "角色扮演"
            },
            {
                "CapabilityName": "InputText",
                "CapabilityValue": "true",
                "Description": "模型是否支持文本输入",
                "DisplayName": "文本输入"
            },
            {
                "CapabilityName": "OutputText",
                "CapabilityValue": "true",
                "Description": "模型是否支持文本输出",
                "DisplayName": "文本输出"
            },
            {
                "CapabilityName": "CompletionsAPI",
                "CapabilityValue": "true",
                "Description": "支持 OpenAI 兼容的 Chat Completions API 调用方式",
                "DisplayName": "Completions API"
            },
            {
                "CapabilityName": "TextGeneration",
                "CapabilityValue": "true",
                "Description": "是否支持文本生成",
                "DisplayName": "文本生成"
            },
            {
                "CapabilityName": "VisualUnderstanding",
                "CapabilityValue": "true",
                "Description": "是否支持视觉理解",
                "DisplayName": "视觉理解"
            }
        ],
        "RequestId": "573c1c3a-a2b3-4429-aed3-8a0ebe58b553",
        "TotalCount": 14
    }
}
```

