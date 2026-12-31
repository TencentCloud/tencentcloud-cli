**Example 1: 创建镜像扫描CICD访问Token**



Input: 

```
tccli csip CreateImageCICDAccessToken --cli-unfold-argument  \
    --MemberId mem-12e1se11 \
    --Name v*******-test***** \
    --Period 30
```

Output: 
```
{
    "Response": {
        "Token": "f871c274-15c0-4b16-b9bc-7dfbd3297ac2",
        "RequestId": "6a81b5d8-8d82-417b-a25f-194af0f27f31"
    }
}
```

