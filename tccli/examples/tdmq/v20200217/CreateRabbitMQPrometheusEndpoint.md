**Example 1: 创建Prometheus接入点**



Input: 

```
tccli tdmq CreateRabbitMQPrometheusEndpoint --cli-unfold-argument  \
    --InstanceId amqp-7j8pk3jp \
    --VpcId vpc-2tjc7g0d \
    --SubnetId subnet-r4xulb4u
```

Output: 
```
{
    "Response": {
        "Status": "CREATING",
        "RequestId": "f61daf46-33ab-42ce-aa99-aeec26f2e782"
    }
}
```

