**Example 1: 倍速控制**



Input: 

```
tccli iss ControlCloudRecord --cli-unfold-argument  \
    --ChannelId 667588a4-e**********c44-3ccd9407a2f7 \
    --Session 3be0710c-************64-a32232572587 \
    --ControlAction play \
    --Scale 0.5
```

Output: 
```
{
    "Response": {
        "RequestId": "9c6be8fe-0403-4b7c-b8ef-9041f92b7bf4"
    }
}
```

**Example 2: 关闭播放**



Input: 

```
tccli iss ControlCloudRecord --cli-unfold-argument  \
    --ChannelId 667588a4-***********c44-3ccd9407a2f7 \
    --Session b1c575b7-c***********5e-1e67de808cf3 \
    --ControlAction stop
```

Output: 
```
{
    "Response": {
        "RequestId": "93e056f3-2d79-4a90-ad26-3eb1666dbef4"
    }
}
```

**Example 3: 暂停**



Input: 

```
tccli iss ControlCloudRecord --cli-unfold-argument  \
    --ChannelId 667588a4-e9********bc44-3ccd9407a2f7 \
    --Session b1c575b7-***********55e-1e67de808cf3 \
    --ControlAction pause
```

Output: 
```
{
    "Response": {
        "RequestId": "ad30e8a1-f643-4716-b063-84952a2a7be9"
    }
}
```

**Example 4: 跳转进度**



Input: 

```
tccli iss ControlCloudRecord --cli-unfold-argument  \
    --ChannelId 667588a4-**********bc44-3ccd9407a2f7 \
    --Session b1c575b7-c***********5e-1e67de808cf3 \
    --ControlAction play \
    --Position 200
```

Output: 
```
{
    "Response": {
        "RequestId": "0815223d-2670-45cb-8ffa-fb4d3b80be95"
    }
}
```

