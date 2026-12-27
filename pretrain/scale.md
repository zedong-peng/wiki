---
layout: concept
areas: [pretrain]
title: Scale
---

[Scaling Laws][scaling-laws-2020] found that prediction error falls in a regular way as the model, the data and the compute grow, while the width and depth of the network matter little. So for a given amount of compute, one can work out how large the model and the data should be.

[DeepSeek-V3][deepseek-v3-2024] is a large model whose training was described in detail: 671 billion parameters, of which 37 billion are used for each token, 14.8 trillion tokens of text, and about 2.79 million H800 GPU hours for the whole training.

{% include refs.md %}
