**Example 1: 导入任务运行中的场景**

一般调用 ImportChcHosts 接口导入后，立即查询会返回此状态

Input: 

```
tccli cvm DescribeChcImportTask --cli-unfold-argument  \
    --TaskId 18
```

Output: 
```
{
    "Response": {
        "TaskResultSet": [],
        "TaskStatus": "RUNNING",
        "RequestId": "f5bc1743-a647-48d5-a50f-986f71755afa"
    }
}
```

**Example 2: 导入失败的场景**

重复导入设备会报错

Input: 

```
tccli cvm DescribeChcImportTask --cli-unfold-argument  \
    --TaskId 580
```

Output: 
```
{
    "Response": {
        "TaskResultSet": [
            {
                "ChcId": "",
                "ErrorCode": "SN_ALREADY_EXISTS",
                "ErrorMsg": "该设备 SN 已导入，请勿重复操作",
                "Result": "FAILED",
                "SerialNumber": "2102************002R"
            }
        ],
        "TaskStatus": "FAILED",
        "RequestId": "b1a4c997-3439-45be-b2fc-5a546cd0d725"
    }
}
```

**Example 3: 导入成功的场景**

导入成功的 SN 会展示其对应的 chcId

Input: 

```
tccli cvm DescribeChcImportTask --cli-unfold-argument  \
    --TaskId 19
```

Output: 
```
{
    "Response": {
        "TaskResultSet": [
            {
                "ChcId": "chc-peomr3nl",
                "ErrorCode": "",
                "ErrorMsg": "",
                "Result": "SUCCESS",
                "SerialNumber": "2102************002Q"
            }
        ],
        "TaskStatus": "SUCCESS",
        "RequestId": "8cb21748-6720-45d2-8d79-790261c37946"
    }
}
```

**Example 4: 导入部分失败的场景**

部分设备导入成功，部分设备导入失败

Input: 

```
tccli cvm DescribeChcImportTask --cli-unfold-argument  \
    --TaskId 150
```

Output: 
```
{
    "Response": {
        "TaskResultSet": [
            {
                "ChcId": "chc-dgk7iovf",
                "ErrorCode": "",
                "ErrorMsg": "",
                "Result": "SUCCESS",
                "SerialNumber": "2102************002Q"
            },
            {
                "ChcId": "",
                "ErrorCode": "SN_ALREADY_EXISTS",
                "ErrorMsg": "该设备 SN 已导入，请勿重复操作",
                "Result": "FAILED",
                "SerialNumber": "2102************002R"
            }
        ],
        "TaskStatus": "PARTIALLY_FAILED",
        "RequestId": "81caaa60-d9ed-429a-915c-c8995fa64543"
    }
}
```

