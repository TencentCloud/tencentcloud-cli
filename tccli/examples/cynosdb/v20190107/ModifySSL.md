**Example 1: ModifySSL**

ModifySSL

Input: 

```
tccli cynosdb ModifySSL --cli-unfold-argument  \
    --ClusterId cynosdbmysql-or36zk9b \
    --InstanceId cynosdbmysql-ins-94jnwnkq \
    --CertType custom \
    --CertId bcLI2t1W
```

Output: 
```
{
    "Response": {
        "TaskId": 11375,
        "RequestId": "38d90ad1-bc94-493c-ac7f-34c5938c35c4"
    }
}
```

