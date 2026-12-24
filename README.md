# 铁柱的神秘代码

<img src="assets/site-logo.svg" alt="铁柱的神秘代码标志" width="112" height="112">

## 题目描述

铁柱最近在学习网络安全，他编写了一个简单的程序来验证自己的学习成果。据说在他的程序中隐藏着一个秘密，只有输入正确的代码才能揭示真相。你能帮助铁柱找到这个秘密吗？

## Docker 与 CI/CD

在项目根目录构建并启动：

```sh
docker build -f docker/Dockerfile -t lixiney-secret-code:local .
docker run --rm -p 127.0.0.1:30000:80 -e 'GZCTF_FLAG=flag{local_test}' lixiney-secret-code:local
```

访问 <http://localhost:30000/>。

向 `main` 推送时，GitHub Actions 发布 `ghcr.io/<owner>/<repo>:latest`，GitLab CI 发布 `$CI_REGISTRY_IMAGE:latest`。
GitHub 使用内置 `GITHUB_TOKEN`，需允许 Actions 写入对应的 GHCR 包；GitLab 需启用 Container Registry，并配置支持 TLS DinD 的特权 Docker Runner（共享 `/certs/client`）。
