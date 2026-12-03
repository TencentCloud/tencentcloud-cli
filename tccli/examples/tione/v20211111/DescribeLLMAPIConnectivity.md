**Example 1: 模型评测第三方API连通性测试**



Input: 

```
tccli tione DescribeLLMAPIConnectivity --cli-unfold-argument  \
    --ThirdPartyAPIInfo.URL http://1.1.1.1
```

Output: 
```
{
    "Response": {
        "Status": "OK",
        "RequestId": "foobar"
    }
}
```

