**Example 1: 生成集群脚本任务**

生成集群脚本任务

Input: 

```
tccli emr AddShellScriptTask --cli-unfold-argument  \
    --InstanceId emr-fhalla \
    --ShellFileList.0.CosFileName test.sh \
    --ShellFileList.0.Domain  \
    --ShellFileList.0.RunOrder 0 \
    --ShellFileList.0.CosSecretId  \
    --ShellFileList.0.WhenRun  \
    --ShellFileList.0.Region ap-guangzhou \
    --ShellFileList.0.Args 1 \
    --ShellFileList.0.Bucket fhada-afjak \
    --ShellFileList.0.CosSecretKey  \
    --ShellFileList.0.AppId 412343214312 \
    --ShellFileList.0.Path  \
    --ShellFileList.0.CosFileURI  \
    --CustomTaskName  \
    --TimeOut 0 \
    --HostUUIDList fhafdlalfdhjafhdakhfdkahd
```

Output: 
```
{
    "Response": {
        "FlowId": 0,
        "RequestId": "fhaldfhlahfdlahfdlahflahdj"
    }
}
```

