**Example 1: 查询日志分析存储语言配置**



Input: 

```
tccli csip DescribeLogAnalysisStorageLanguage --cli-unfold-argument  \
    --MemberId mem-*********************6bd
```

Output: 
```
{
    "Response": {
        "StorageLanguageList": [
            {
                "AppId": 260199982,
                "Language": "zh",
                "Product": "csip_soc"
            }
        ],
        "RequestId": "926771e3-7ec6-41b3-a734-061dff63312b"
    }
}
```

