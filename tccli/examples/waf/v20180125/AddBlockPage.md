**Example 1: 添加自定义拦截页面**

添加自定义拦截页面

Input: 

```
tccli waf AddBlockPage --cli-unfold-argument  \
    --Name good \
    --Status 404 \
    --ContentType application/json \
    --Html <html>forbidden</html>
```

Output: 
```
{
    "Response": {
        "RequestId": "90e0db5b-bfaf-43d7-9929-ebf55176e293"
    }
}
```

