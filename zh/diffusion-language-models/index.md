---
layout: topic
area: diffusion-language-models
title: 扩散语言模型
description: 不从左往右写，一次填很多位置的语言模型。
---

这类模型大多从一串掩码开始，分几遍填完。遍数越少越快，但同一遍里填的位置看不到彼此的结果，质量可能下降。解码方面的工作大多在处理这个取舍。
