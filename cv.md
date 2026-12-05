# Davi Araujo Dal Fabbro

**Machine Learning Engineer | Computer Vision & Inference Systems**  
Tokyo, Japan · Permanent resident of Japan  
[fabda01@gmail.com](mailto:fabda01@gmail.com) · [LinkedIn](https://www.linkedin.com/in/ddfabbro) · [GitHub](https://github.com/ddfabbro) · [Stack Overflow](https://stackoverflow.com/users/6327658/fabda01) · [Website](https://ddfabbro.github.io)

## Highlights

- ML and computer vision engineer with 8+ years of experience. First engineer hired for R.D.Works’ facial recognition business, reporting directly to the CEO and leading ML development.
- Led the production rollout of the company’s core inference service, migrating to NVIDIA Triton to enable GPU inference and batching, which reduced model inference time by approximately 10×.
- Worked directly with customers to define technical requirements, troubleshoot integrations, and develop and test ML solutions on-site in secure, offline environments.

## Experience

### R.D.Works / Melon Technologies · Japan

**Facial Recognition Consultant → Founding Machine Learning Engineer** · October 2020 – Present

First ML engineer hired to establish R.D.Works’ facial recognition business, reporting directly to the CEO and owning ML development from research through production deployment. Continued through the launch of Melon Technologies in 2023 and advised on technical decisions with the CTO of Saffe, our facial biometrics technology partner.

- **Rebuilt the core inference library, delivering beta in six months and production within a year.** Added NVIDIA Triton GPU inference and batching with interchangeable inference engines and model-specific tensor processing, simplifying engine swaps and new-model integration. Selected Triton to enable dynamic model loading for faster model iteration, testing, and release. The service powers the main cloud API for multiple clients and enabled downstream teams to pursue local deployments on NVIDIA Jetson GPUs, opening new business opportunities.
- **Improved face verification through distributed PyTorch training on 64 V100 GPUs.** On internal benchmarks, correct acceptance rose from 60% to 80% for masked faces at 0.01% FAR, and from 90% to 98% for unmasked faces at 0.001% FAR.
- **Improved correct acceptance in presentation attack detection (liveness) from approximately 80% to 98% at 0.01% FAR** by evaluating a larger backbone on the same dataset. Built the supporting pipeline with experiment tracking, interchangeable backbones, and configurable sampling across genuine/attack classes, attack types, customers, capture contexts, and cameras.
- **Owned two Saffe submissions to the NIST FATE liveness evaluation**, both tying for first at the convenience and security operating points in the Type 8 video impersonation test. [NISTIR 8491, Table 38](https://nvlpubs.nist.gov/nistpubs/ir/2023/NIST.IR.8491.pdf)
- **Enabled deployment in restricted customer environments.** Converted and optimized models for Renesas RZ/V2M hardware, designed an air-gapped licensing server, and developed and tested software on customer premises. Joined sales-led visits to troubleshoot integrations and define specifications for API and native-library deployments.
- **Enabled masked-face detection, recognition, and liveness during COVID-19** by extending the C++ inference library. Also added Windows support.

### Kyoto Robotics · Japan

**Computer Vision Software Engineer** · May 2019 – October 2020

- Developed C++ computer vision software for robotics, including 2D image processing with OpenCV and 3D point-cloud processing.

### Saffe Payments

**Computer Vision Software Engineer** · July 2018 – March 2019

- Contributed model modernization research that increased true acceptance from 76.60% to 99.46% at a 0.01% false match rate on NIST FRVT’s VISA benchmark, comparing the earlier model (`saffe-001`) with the updated submission (`saffe-002`). [NIST FRVT results](https://www.nist.gov/system/files/documents/2019/09/11/frvt_report_2019_09_11.pdf)
- Accelerated liveness detection inference through network layer pruning using Python and Caffe.

## Technical Skills

- **Production ML and MLOps** — NVIDIA Triton, ONNX Runtime, OpenVINO, model serving, inference optimization, GPU inference, batching, NVIDIA Jetson, edge AI
- **Machine learning** — PyTorch, TensorFlow, Keras, distributed training, experiment tracking, imbalanced-data sampling, DVC
- **Software and infrastructure** — Python, C++, NumPy, OpenCV, scikit-learn, AWS, Docker, Linux, Git, CMake, CI/CD

## Engineering Approach

- **Simplicity and maintainability** — Clear, readable code and practical designs guided by [KISS](https://en.wikipedia.org/wiki/KISS_principle) and [YAGNI](https://en.wikipedia.org/wiki/You_aren%27t_gonna_need_it).
- **Evidence and troubleshooting** — Test assumptions through reproducible experiments and isolate issues with minimal reproducible examples.
- **Practical delivery** — Validate with an MVP, then iterate.
- **Ethics, fairness, and collaboration** — Act with integrity, treat people fairly, and encourage open, respectful discussion.

## Open Source

**Tiny RetinaFace** · [GitHub](https://github.com/ddfabbro/tiny-retinaface) · [PyPI](https://pypi.org/project/tiny-retinaface/)

- Published a Python face detection package using open-source RetinaFace and pretrained ONNX weights. Vectorized anchor generation with NumPy, allowing one model instance to generate anchors on demand and process images of different sizes.

## Education

**Centro Universitário FEI · Brazil**

**MSc, Electrical Engineering** · 2016–2018

Research in image processing, machine learning, and optimization. CAPES/CNPq scholarship, Best Thesis Award, and Academic Distinction.

**Bachelor’s degree, Electrical Engineering (Automation and Control)** · 2011–2015

## Languages

Portuguese — Native · English — Full professional proficiency · Japanese — JLPT N2, December 2022

## Interests

Hiking, fixed-gear cycling, history, maps, geography, and studying Japanese.
