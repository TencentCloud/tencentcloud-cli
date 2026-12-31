**Example 1: 自定义页面应用规则展示**



Input: 

```
tccli waf DescribeCustomPageRule --cli-unfold-argument  \
    --PageId 8388717
```

Output: 
```
{
    "Response": {
        "RequestId": "2b51e712-f7c2-4b14-86a4-bb56b13caf19",
        "RuleList": [
            {
                "Domain": "hello.testwaf.com",
                "RuleID": "1100323394",
                "SceneID": "",
                "Type": "batch"
            },
            {
                "Domain": "gzip.testwaf.com",
                "RuleID": "1100323394",
                "SceneID": "",
                "Type": "batch"
            },
            {
                "Domain": "ggzipfxk.testwaf.com",
                "RuleID": "1100323394",
                "SceneID": "",
                "Type": "batch"
            },
            {
                "Domain": "test0999.testwaf.com",
                "RuleID": "1100323394",
                "SceneID": "",
                "Type": "batch"
            },
            {
                "Domain": "test0999.testwaf.com",
                "RuleID": "",
                "SceneID": "",
                "Type": "domain"
            },
            {
                "Domain": "ggzipfxk.testwaf.com",
                "RuleID": "1900035479",
                "SceneID": "",
                "Type": "cc"
            }
        ],
        "TotalCount": 6
    }
}
```

