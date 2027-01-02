---
layout: daily-article
title: 动力学校验
math: true
---

异亮氨酸（isoleucine）和缬氨酸（valine）的结构只差一个亚甲基（$\text{-CH}_2-$）。二者与异亮氨酰-tRNA 合成酶结合时，结合自由能差 $\Delta\Delta G$ 非常有限。按热力学平衡下的玻尔兹曼分布估算，酶把缬氨酸错认成异亮氨酸的错误率大约是：

$$
f_0 = e^{-\Delta\Delta G / k_B T} \approx 10^{-2}
$$

如果蛋白质合成真按 $1\%$ 的错误率进行，一条 300 个氨基酸的蛋白质完全不出错的概率只有 $(0.99)^{300} \approx 4.9\%$。实际测量中，tRNA 氨酰化与蛋白质翻译的错误率约为 $10^{-4}$，DNA 复制更是低至 $10^{-8}\text{–}10^{-10}$。

1976 年的一项经典实验（[Hopfield et al., PNAS 1976](https://www.pnas.org/doi/10.1073/pnas.73.4.1164)）测量了异亮氨酰-tRNA 合成酶装载氨基酸时消耗的 ATP：每装载一个正确的异亮氨酸，平均消耗 1.5 个 ATP，意味着约三分之一的正确中间体在中途被丢弃；而每错误装载一个缬氨酸，平均消耗 270 个 ATP。

## 热力学平衡的限制 {#equilibrium}

如果整个酶促反应处于热力学平衡态（没有外部自由能输入），那么无论反应网络多复杂、中间态有多少个，微观可逆性都会要求系统满足细致平衡（detailed balance）：沿着任意闭合环路，正向速率常数之积等于逆向速率常数之积。

因此，任意中间态与初始游离态之间的平衡浓度比只取决于起终点的自由能差 $\Delta G$，与中间路径无关。正确底物 $R$ 与错误底物 $W$ 在平衡态下的误配比固定为 $f_0 = e^{-\Delta\Delta G / k_B T}$。串联多道平衡态筛选而不引入耗散，并不能降低这一误配比。细胞要做的，是在不改变底物的情况下，把同一份 $\Delta\Delta G$ 独立地使用两次。

## 消耗能量打破细致平衡 {#mechanism}

[Hopfield（1974）](https://www.pnas.org/doi/10.1073/pnas.71.10.4135)提出了动力学校验（kinetic proofreading），[Ninio（1975）](https://www.sciencedirect.com/science/article/abs/pii/S0300908475801398)次年独立提出了同类机制。其基本过程分为三步：

1. **结合识别**：酶 $E$ 与底物结合形成复合物 $ER$ 或 $EW$。由于结合自由能差，错误复合物相对于正确复合物的比例为 $f_0$。
2. **不可逆激活**：ATP 或 GTP 水解驱动一步几乎不可逆的跃迁，把复合物推入激活态 $ER^{\ast}$ 或 $EW^{\ast}$。由于逆向回流被切断，激活态后续的命运由各条路径的反应速率决定。
3. **再次筛选**：激活态可以继续反应生成产物（速率为 $v$），也可以解离丢弃（正确底物解离速率 $l_R$，错误底物解离速率 $l_W$，满足 $l_R / l_W \approx f_0$）。

对底物 $X \in \\{R, W\\}$，激活态成功生成产物的概率是 $\frac{v}{v + l_X}$。经过第二轮筛选后的总错误率为：

$$
f = f_0 \cdot \frac{v + l_R}{v + l_W}
$$

当最终反应很慢（$v \ll l_R \ll l_W$）时，第二轮的区分因子逼近 $\frac{l_R}{l_W} = f_0$，于是：

$$
f_{\min} = f_0^2
$$

串联 $n$ 级不可逆校验，理论下限可降至 $f_0^{n+1}$。

为了给错误底物留出足够的解离时间，$l_R$ 必须与 $v$ 相当甚至更大，因此即使是正确的异亮氨酸，也有约三分之一在消耗 ATP 后被丢弃。两种底物对应的 ATP 消耗之比为 $1.5 / 270 = 1/180$，相当于在 $10^{-2}$ 的平衡错误率基础上再降低约两个数量级，达到 $\sim 10^{-4}$。

## 速度、精度与能耗 {#tradeoffs}

如果 $v$ 无限小，错误率逼近 $f_0^2$，但吞吐量趋近于零；反过来加快 $v$，错误率会退化回 $f_0$。[Murugan、Huse 与 Leibler（2012）](https://www.pnas.org/doi/10.1073/pnas.1119911109)以及 [Banerjee、Kolomeisky 与 Igoshin（2017）](https://www.pnas.org/doi/10.1073/pnas.1614838114)研究了速度、精度与能耗之间的取舍：核糖体与 DNA 聚合酶为了维持足够的合成吞吐量，会在一定程度上牺牲最高精度。

## 其他领域中的类似机制 {#connections}

- **T 细胞识别**：T 细胞受体（TCR）需要在大量自身肽中识别少量外来抗原，两者的平衡亲和力有时只差几倍。[McKeithan（1995）](https://www.pnas.org/doi/10.1073/pnas.92.11.5042)指出，TCR 触发免疫激活需要依次完成多步磷酸化，配体一旦中途脱落，进程就会重置。多级动力学校验因此能把几倍的结合寿命差异放大成接近开关的决策。
- **计算中的校验**：LLM 推理中的拒绝采样和 Best-of-N，以及硬件中的校验与重试，同样通过消耗额外计算、容忍部分候选被丢弃来提高可靠性。标准的[投机解码](https://arxiv.org/abs/2211.17192)则保证输出分布与目标模型一致，其中目标模型的拒绝会丢弃草稿 token，这与动力学校验并不完全同构。
- **与 [Landauer 原理](../landauer-principle/)的关系**：[Landauer 原理](../landauer-principle/)说明擦除信息必须耗散能量；动力学校验说明，要让识别精度超过热力学平衡下的上限，系统需要持续消耗自由能，维持非平衡稳态。

## 参考来源 {#references}

1. Hopfield, J. J. (1974). Kinetic Proofreading: A New Mechanism for Reducing Errors in Biosynthetic Processes Requiring High Specificity. PNAS, 71(10), 4135–4139. [PNAS](https://www.pnas.org/doi/10.1073/pnas.71.10.4135)
2. Ninio, J. (1975). Kinetic amplification of enzyme discrimination. Biochimie, 57(5), 587–595. [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0300908475801398)
3. Hopfield, J. J., Yamane, T., Yue, V., & Coutts, S. M. (1976). Direct experimental evidence for kinetic proofreading in amino acylation of tRNAIle. PNAS, 73(4), 1164–1168. [PNAS](https://www.pnas.org/doi/10.1073/pnas.73.4.1164)
4. McKeithan, T. W. (1995). Kinetic proofreading in T-cell receptor signal transduction. PNAS, 92(11), 5042–5046. [PNAS](https://www.pnas.org/doi/10.1073/pnas.92.11.5042)
5. Murugan, A., Huse, D. A., & Leibler, S. (2012). Speed, dissipation, and error in kinetic proofreading. PNAS, 109(30), 12034–12039. [PNAS](https://www.pnas.org/doi/10.1073/pnas.1119911109)
6. Banerjee, K., Kolomeisky, A. B., & Igoshin, O. A. (2017). Elucidating interplay of speed and accuracy in biological error correction. PNAS, 114(20), 5183–5188. [PNAS](https://www.pnas.org/doi/10.1073/pnas.1614838114)
