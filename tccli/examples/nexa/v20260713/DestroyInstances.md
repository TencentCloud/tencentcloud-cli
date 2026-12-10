**Example 1: 示例1 销毁单个实例**

<p>返回流程ID，销毁由后台流程异步完成；实例状态可通过 DescribeInstanceDetail 观察</p>

Input: 

```
tccli nexa DestroyInstances --cli-unfold-argument  \
    --InstanceIds tdsqlnexa-99918e45
```

Output: 
```
{
    "Response": {
        "FlowId": "tdsqlnexa-99918e45-destroy-instance-1796626481842264814",
        "RequestId": "851e7d0b-b526-48a2-a3c4-8f0c11294509"
    }
}
```

