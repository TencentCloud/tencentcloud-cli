**Example 1: 更新分析空间**

更新分析空间

Input: 

```
tccli databuddy UpdateAnalysisSpace --cli-unfold-argument  \
    --AnalysisSpaceId 867787826435899392 \
    --WorkspaceId 17761588656557477 \
    --ExampleQuestions '示例问题 1' \
    --Name UpdateAnalysisSpace \
    --Description UpdateAnalysisSpace
```

Output: 
```
{
    "Response": {
        "Data": {
            "AnalysisSpaceId": "867787826435899392"
        },
        "RequestId": "5a41f61b-cc08-4120-97e3-1490566377cc"
    }
}
```

**Example 2: 更新分析空间1**

更新分析空间1

Input: 

```
tccli databuddy UpdateAnalysisSpace --cli-unfold-argument  \
    --AnalysisSpaceId 868269694226710528 \
    --WorkspaceId 17697667906247629 \
    --ExampleQuestions 今日营业额多少 \
    --HomepageImage https://wedata.cdn.tencent.com/w3/20260910225218-1b75075/static/image/images/banner-img.36ae01a3.png \
    --WelcomeMessage 上午好
```

Output: 
```
{
    "Response": {
        "Data": {
            "AnalysisSpaceId": "868269694226710528"
        },
        "RequestId": "7358886e-3537-463d-915e-46b6a4179050"
    }
}
```

