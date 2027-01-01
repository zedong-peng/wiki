---
layout: daily-article
title: Cerebellar prediction
math: true
---

You cannot tickle yourself. Even when you know the touch is coming and try to relax, self-generated sensations feel attenuated compared to identical external ones. This reveals a core function of the cerebellum: predicting the sensory consequences of one's own actions and subtracting them from incoming signals.

## Delay and the tickle experiment {#tickle}

[Blakemore, Frith, and Wolpert (1999)](https://pubmed.ncbi.nlm.nih.gov/10511643/) had subjects push a lever with one hand while a coupled robot stroked their other palm. Subjects always knew they controlled the touch. When the robot introduced 0–200 ms delays or spatial rotations between the push and the stroke, ticklishness increased with the perturbation. At sufficient delay, self-touch felt like external touch.

## The problem of neural delay {#delay}

Myelinated nerve fibers conduct at tens of meters per second—orders of magnitude slower than electrical signals in silicon. Adding synaptic transmission and cortical processing, visual feedback for motor correction takes 100–200 ms.

In the frequency domain, pure delay $\tau$ has transfer function $e^{-s\tau}$: it adds phase lag $-\omega\tau$ that grows linearly with frequency. At high frequencies, phase margin shrinks, and a feedback controller responding to delayed state can oscillate or diverge. Fast, stable movement requires feedforward prediction, not faster nerves.

## Efference copy and the Smith predictor {#smith}

When motor cortex sends a command $u_t$ to muscles, it also sends an efference copy to the cerebellum. There, an internal forward model predicts the next body state:

$$
\hat{x}_{t+1} = f(\hat{x}_t, u_t)
$$

[Miall, Weir, Wolpert, and Stein (1993)](https://www.tandfonline.com/doi/abs/10.1080/00222895.1993.9942050) proposed that the cerebellum functions as a Smith predictor with two loops:

1. **Fast internal loop**: The forward model outputs the predicted state immediately, bypassing sensory delay. The controller closes the loop on prediction, enabling high-bandwidth control.
2. **Slow sensory loop**: Real sensory feedback $y_{t-\tau}$ arrives delayed. The cerebellum passes its prediction through a matched internal delay to produce $\hat{y}_{t-\tau}$, then computes the sensory prediction error:

$$
e_t = y_{t-\tau} - \hat{y}_{t-\tau}
$$

This error updates the forward model and corrects drift, without destabilizing the fast loop.

## Sensory attenuation {#attenuation}

[Blakemore, Wolpert, and Frith (2000)](https://pubmed.ncbi.nlm.nih.gov/10943682/) showed that when forward-model prediction matches sensory input ($e_t \approx 0$), the brain attenuates the sensation—somatosensory and anterior cingulate cortex activate less than for external stimuli. When prediction fails (delay or spatial mismatch), the error grows and attenuation drops. This is why you cannot tickle yourself: your prediction is too good.

## Bayesian fusion of prediction and sensation {#bayesian}

[Wolpert, Ghahramani, and Jordan (1995)](https://doi.org/10.1126/science.7569931) found that errors in hand-position estimation under darkness and external force match optimal state estimation. [Körding and Wolpert (2004)](https://www.nature.com/articles/nature02169) showed that the brain fuses prior predictions and sensory observations by precision (inverse variance):

$$
\hat{x} = (1 - K)\mu_p + K y, \qquad K = \frac{\sigma_p^2}{\sigma_p^2 + \sigma_s^2}
$$

When sensory signals are noisy, the brain relies more on prediction; when prediction is uncertain, sensation dominates.

## Calibration by prediction error {#calibration}

[Shadmehr, Smith, and Krakauer (2010)](https://doi.org/10.1146/annurev-neuro-060909-153135) reviewed motor adaptation experiments showing that the forward model is calibrated by sensory prediction error, not task error. Even when continued adaptation harms task performance, the motor system still adjusts to reduce prediction error. This mirrors speculative execution in processors: branch misprediction triggers pipeline flush and retraining, while correct predictions proceed without interruption.
