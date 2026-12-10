**Example 1: 修改apm业务系统与其他产品的关联关系**

修改apm业务系统与其他产品的关联关系

Input: 

```
tccli apm ModifyApmAssociation --cli-unfold-argument  \
    --ProductName Prometheus \
    --Status 2 \
    --InstanceId apm-059oXBfTL \
    --PeerId prom-26july28
```

Output: 
```
{
    "Response": {
        "RequestId": "9f3e2957-bdf4-4485-98fa-fd7119ec6800"
    }
}
```

**Example 2: 关联 TDEM 业务系统与 APM 业务系统**

关联 TDEM 业务系统与 APM 业务系统。一个 APM 业务系统可绑定多个 TDEM 业务系统（可跨地域），每条 (PeerId, PeerRegion) 为一条关联记录；Status 传 2 表示解除关联

Input: 

```
tccli apm ModifyApmAssociation --cli-unfold-argument  \
    --ProductName TDEM \
    --Status 1 \
    --InstanceId apm-xxxxxxxx \
    --PeerId tdem-xxxxxxxx \
    --PeerRegion ap-shanghai
```

Output: 
```
{
    "Response": {
        "RequestId": "9f3e2957-bdf4-4485-98fa-fd7119ec6800"
    }
}
```

