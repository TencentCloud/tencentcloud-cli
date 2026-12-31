**Example 1: 创建应用**

创建应用

Input: 

```
tccli tem CreateApplication --cli-unfold-argument  \
    --ApplicationName tem-app \
    --Description demo application \
    --CodingLanguage JAVA \
    --RepoType 0
```

Output: 
```
{
    "Response": {
        "RequestId": "81f74023-563c-437d-abf7-8139449ef178",
        "Result": "app-xxxxxx"
    }
}
```

