**Example 1: 创建推送目的地为 EdgeOne 日志库的日志投递任务**

创建目的地为 EdgeOne 日志库 的日志投递任务，推送目的地为另一站点(ZoneId = zone-3qcox8or8ccl) 下的日志库(LogStoreId = 29b7e673-ce4a-4014-897f-a1ad06120a5d)， 投递数据范围为 domain.example.com 在中国大陆境内产生的七层访问日志，包含字段有 RequestID、ClientIP、RequestTime，配置采样比例为 60.5%。

Input: 

```
tccli teo CreateRealtimeLogDeliveryTask --cli-unfold-argument  \
    --ZoneId zone-2z55fgysdtmc \
    --TaskName test_log_task \
    --TaskType edgeone_logstore \
    --EntityList domain.example.com \
    --LogType l7-access-logs \
    --Area mainland \
    --Fields RequestID ClientIP RequestTime \
    --LogStoreDeliveryInfo.ZoneId zone-3qcox8or8ccl \
    --LogStoreDeliveryInfo.LogStoreId 29b7e673-ce4a-4014-897f-a1ad06120a5d \
    --Sample 605
```

Output: 
```
{
    "Response": {
        "TaskId": "26580056-1187-43ed-b2c7-ecdb5bae0b46",
        "RequestId": "5e0a2b4e-df6d-4d2a-ac39-1706cbf8a703"
    }
}
```

**Example 2: 创建目的地为S3 兼容（兼容 SigV4 鉴权算法）的对象存储的配置信息的日志投递任务，投递数据范围为 domain.example.com 在中国大陆境内产生的七层访问日志**

创建目的地为S3 兼容（兼容 SigV4 鉴权算法）的对象存储的配置信息的日志投递任务，投递数据范围为 domain.example.com 在中国大陆境内产生的、请求最终安全处置方式为拦截或挑战的七层访问日志，包含字段有 RequestID、ClientIP、RequestTime，不开启日志采样，开启日志投递压缩，并且在投递日志时携带自定义请求头 Vendor，值固定为 EdgeOne，存储桶选择的是 腾讯云的 COS。

Input: 

```
tccli teo CreateRealtimeLogDeliveryTask --cli-unfold-argument  \
    --ZoneId zone-2z55fgysdtmc \
    --TaskName test_log_task \
    --TaskType s3 \
    --EntityList domain.example.com \
    --LogType l7-access-logs \
    --Area mainland \
    --Fields RequestID ClientIP RequestTime \
    --CustomFields.0.Name ReqHeader \
    --CustomFields.0.Value Accept-Language \
    --CustomFields.0.Enabled True \
    --Sample 605 \
    --S3.Endpoint https://example.cos.ap-guangzhou.myqcloud.com \
    --S3.Region ap-guangzhou \
    --S3.Bucket example-bucket-4-1310765013/example-4-1310765013/logs/EdgeOne/test \
    --S3.CompressType  \
    --S3.AccessId 你的存储桶访问密钥 ID \
    --S3.AccessKey 你的存储桶访问密钥 KEY
```

Output: 
```
{
    "Response": {
        "TaskId": "26580056-1187-43ed-b2c7-ecdb5bae0b46",
        "RequestId": "5e0a2b4e-df6d-4d2a-ac39-1706cbf8a703"
    }
}
```

**Example 3: 创建目的地为腾讯云 CLS 的日志投递任务**

创建目的地为腾讯云 CLS 的日志投递任务，投递数据范围为 domain.example.com 在中国大陆境内产生的七层访问日志，包含字段有 RequestID、ClientIP、RequestTime 以及从 Accept-Language 请求头中提取的字段值和使用自定义表达式字段命名为 content_type 的字段，配置采样比例为 60.5%。

Input: 

```
tccli teo CreateRealtimeLogDeliveryTask --cli-unfold-argument  \
    --ZoneId zone-2z55fgysdtmc \
    --TaskName test_log_task \
    --TaskType cls \
    --EntityList domain.example.com \
    --LogType l7-access-logs \
    --Area mainland \
    --Fields RequestID ClientIP RequestTime \
    --CustomFields.0.Name ReqHeader \
    --CustomFields.0.Value Accept-Language \
    --CustomFields.0.Enabled True \
    --CustomExpressionFields.0.Name content_type \
    --CustomExpressionFields.0.Expression ${http.request.headers["Content-Type"]} \
    --Sample 605 \
    --CLS.LogSetId 1a6efff1-0e40-4d37-a4ed-02c92513406b \
    --CLS.TopicId 0b3a07c0-5cf6-4017-8a75-cd4459aea588 \
    --CLS.LogSetRegion ap-guangzhou
```

Output: 
```
{
    "Response": {
        "TaskId": "26580056-1187-43ed-b2c7-ecdb5bae0b46",
        "RequestId": "5e0a2b4e-df6d-4d2a-ac39-1706cbf8a703"
    }
}
```

**Example 4: 创建目的地为自定义 HTTP 服务的日志投递任务**

创建目的地为自定义 HTTP 服务的日志投递任务，投递数据范围为 domain.example.com 在中国大陆境内产生的、请求最终安全处置方式为拦截或挑战的七层访问日志，包含字段有 RequestID、ClientIP、RequestTime，不开启日志采样，开启日志投递压缩，并且在投递日志时携带自定义请求头 Vendor，值固定为 EdgeOne。

Input: 

```
tccli teo CreateRealtimeLogDeliveryTask --cli-unfold-argument  \
    --ZoneId zone-2z55fgysdtmc \
    --TaskName test_log_task \
    --TaskType custom_endpoint \
    --EntityList domain.example.com \
    --LogType l7-access-logs \
    --Area mainland \
    --Fields RequestID ClientIP RequestTime \
    --Sample 1000 \
    --DeliveryConditions.0.Conditions.0.Key SecurityAction \
    --DeliveryConditions.0.Conditions.0.Operator equal \
    --DeliveryConditions.0.Conditions.0.Value Deny JSChallenge ManagedChallenge \
    --CustomEndpoint.Url http://custom_endpoint/access_log/post \
    --CustomEndpoint.CompressType gzip \
    --CustomEndpoint.Headers.0.Name Vendor \
    --CustomEndpoint.Headers.0.Value EdgeOne
```

Output: 
```
{
    "Response": {
        "TaskId": "26580056-1187-43ed-b2c7-ecdb5bae0b46",
        "RequestId": "5e0a2b4e-df6d-4d2a-ac39-1706cbf8a703"
    }
}
```

