**Example 1: 查询 RabbitMQ Prometheus 接入点**



Input: 

```
tccli tdmq DescribeRabbitMQPrometheusEndpoint --cli-unfold-argument  \
    --InstanceId amqp-o57v5ov5
```

Output: 
```
{
    "Response": {
        "PrometheusEndpointInfo": {
            "NodePrometheusAddress": [
                "rabbit@rabbitmq-broker-0.rabbitmq-broker-internal.amqp-o57v5ov5.svc.cluster.local:15692"
            ],
            "PrometheusEndpointStatus": "ON",
            "VpcEndpointInfo": {
                "SubnetId": "subnet-jcqw88jc",
                "VpcDataStreamEndpointStatus": "ON",
                "VpcEndpoint": "http://amqp-o57v5ov5-gz-hv4udh8p-jcqw88jc-p.amqp.tencenttdmq.com:15692",
                "VpcId": "vpc-hv4udh8p"
            },
            "VpcPrometheusEndpoint": [
                "amqp-o57v5ov5-gz-hv4udh8p-jcqw88jc-p.amqp.tencenttdmq.com:7001"
            ]
        },
        "Status": "ON",
        "RequestId": "04f922e9-540d-41c0-8124-b774afbb4ade"
    }
}
```

