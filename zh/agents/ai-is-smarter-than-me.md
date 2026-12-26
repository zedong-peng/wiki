---
topic: agents
ref: geohot-ai-is-smarter-than-me-2026
title: AI 现在比我聪明了
---

<figure id="reality">
  <a href="{{ '/assets/wait-but-why-reality.png' | relative_url }}"><img src="{{ '/assets/wait-but-why-reality.png' | relative_url }}" width="1012" height="838" alt="AI 的红线在很短的时间里先后穿过 DUMB HUMAN 和 EINSTEIN 两条虚线。左边的人还在笑，右边的人已经目瞪口呆。"></a>
  <figcaption>George Hotz 在文中引用了 Tim Urban 2015 年画的这张图。原图见 Wait But Why 的 <a href="https://waitbutwhy.com/2015/01/artificial-intelligence-revolution-1.html">The AI Revolution: The Road to Superintelligence</a>。</figcaption>
</figure>

> 知道这一天迟早会来，和亲眼看着它今天就来了，是两回事。
>
> George Hotz（geohot）

看那两条挨得最近的虚线。人和人之间再大的智力差距，在图里也都挤在绿线和橙线之间。左边的人还在笑，右边的人已经笑不出来了。红线穿过这两条虚线，只用了两个小人之间那么一点时间。

横轴上没有刻度。Hotz 写的是自己什么时候意识到，红线已经穿过了他站的地方。

## 哪三件事让他改了主意

Hotz 15 岁时就想过，总有一天机器会样样都比他强。可直到最近，他还觉得这一轮模型的进步快到头了。

**写一小段代码。** Astra 6.2 常能想出比他更好的写法。他让几个模型做 10-411 课程第一周的作业，只有 Astra 通过了所有隐藏测试，代码长度约为 Kimi、Opus 或 GLM 的三分之一。

**写 GPU kernel。** Gemini Neon 是第一个让他觉得自己写不过的模型。他一直想给 tinygrad 做个能自动搜出高性能 kernel 的工具，最后发现大模型就能干这件事。

**优化服务器。** 他让 Fable 5.2 指挥多个 Opus，照着跑分结果反复优化 freegpt.party 用的 tinygrad 服务器。Hotz 觉得，给他同样的时间，他做不到这个性能。

作业比的是几个模型交上来的代码。至于自己能不能赢过模型，Hotz 给的是个人判断，文中没有列出他和模型同场测试的成绩。

有人读完以为他认输了。他在[第二天的回应][geohot-get-in-losers-2026]里说，比他聪明的人一直都有，AI 妙就妙在太好雇了。

{% include refs.md %}
