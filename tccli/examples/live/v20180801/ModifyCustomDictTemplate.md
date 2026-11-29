**Example 1: 示例**



Input: 

```
tccli live ModifyCustomDictTemplate --cli-unfold-argument  \
    --CustomDictTemplate.TemplateId 8388608 \
    --CustomDictTemplate.Name hotword \
    --CustomDictTemplate.Description Descrip \
    --CustomDictTemplate.Type term \
    --CustomDictTemplate.Source zh \
    --CustomDictTemplate.Target en \
    --CustomDictTemplate.Reversible False \
    --CustomDictTemplate.TermPhrase.0.Source 生活 \
    --CustomDictTemplate.TermPhrase.0.Target life
```

Output: 
```
{
    "Response": {
        "RequestId": "32bb92b5-ec4f-4693-8914-f195b0b8db68",
        "TemplateId": 8388608
    }
}
```

