**Example 1: 删除 RabbitMQ Prometheus 接入点**



Input: 

```
tccli tdmq DeleteRabbitMQPrometheusEndpoint --cli-unfold-argument  \
    --InstanceId amqp-jero744g \
    --VpcId vpc-xxxxxxxx \
    --SubnetId subnet-xxxxxxxx \
    --VpcEndpoint 10.0.0.1:15692
```

Output: 
```
{
    "Response": {
        "RequestId": "db5e4d5f-e2c5-4a17-9fbd-484ec2d98324",
        "Message": "删除请求已受理，请稍后查询状态"
    }
}
```

