**Example 1: 调用提示词增强**



Input: 

```
tccli live EnhanceAvatarEditingPrompt --cli-unfold-argument  \
    --ChannelId live_editing_s3_test \
    --ImageUrls https://************************************.myqcloud.com/change/4.png \
    --Prompt 图中的衣服替换到视频中的模特身上
```

Output: 
```
{
    "Response": {
        "Prompt": "# Multimodal Input Description\n<Video1>: The reference source video for local clothing editing. Preserve source subject positions, poses, motion trajectories, interactions, camera movement, framing, action order and timing. Retain source content, scene structure and spatial relationships outside the declared edits.\n\n# Style and Tone\nPreserve the source video's overall visual style and scene lighting outside the declared edits.\nApply any specified visual treatment to the target clothing. Coordinate the item's local shading, shadows and edges with its surroundings.\n\n# Subject and Scene\n<Subject1>: the clothing from the image.\n<Scene1>: The original environment and background in <Video1>.\n\n# Retention Analysis\n<Subject1>: Replace only the existing clothing worn by the model in the video in <Video1> with <Subject1>. Limit the clothing change to the clothing worn by the model in the video. Apply this edit only in source shots where the selected wearer and the specified region are visible. Use the specified design and appearance. Preserve the wearer's identity and other clothing outside the declared edits.\n<Scene1>: Preserve the source background and underlying geometry and layout outside the declared edits.\n<Video1>: fully_preserved for source subject positions, poses, motion trajectories, interactions, camera movement, framing, action order and timing. Retain original content outside the declared edit scopes.\n\n# Overlays\nPreserve existing screen overlays outside the declared edit scope.\n\n# Summary\nReplace only the existing clothing worn by the model in the video in <Video1> with <Subject1>. Limit the clothing change to the clothing worn by the model in the video. Outside the explicitly edited attributes, preserve original identities, other appearance, scene, motion, camera and timing.",
        "RequestId": "8b1a588a-503e-4466-bb15-13bc391e4c91"
    }
}
```

