**Example 1: 上传一个文本附件**

将 hello.txt 的原始字节进行标准 Base64 编码，通过 FileContent 上传到指定会话。上传成功后，将返回的 ArtifactId 放入同一会话 ACP session/prompt 的 params._meta["codebuddy.ai"].artifactIds 中发送；上传本身不会发起对话。需要保留附件在文本中的位置时，可在 prompt 中使用带 attachment 元数据的文本块引用该 ArtifactId。较大的文件可先以 FileSize 登记，按返回的 UploadUrl 和 UploadHeaders 向 COS 上传原始文件，再以 ArtifactId 调用本接口确认；确认成功后才能在消息中引用。上方参数值分别展示内容上传、登记和确认三个模式；FileContent、FileSize、ArtifactId 互斥，不应同时传入。示例 ID、上传地址和时间均为展示值，上传地址不可直接使用，实际调用请使用服务返回的值。

Input: 

```
tccli workbuddyenterprise UploadSessionAttachment --cli-unfold-argument  \
    --SessionId 2100000000000000001 \
    --FileName hello.txt \
    --ContentType text/plain \
    --FileContent aGVsbG8K
```

Output: 
```
{
    "Response": {
        "ArtifactId": "01960000-0000-7000-8000-000000000001",
        "RequestId": "00000000-0000-4000-8000-000000000002"
    }
}
```

