# vllm-serve：CUDA 12.9 构建下 `serve.py` 清除 `CUDA_LIB_PATH`，导致 FlashInfer 预加载系统 CUDA 12 的 `libcudart.so.12` 并触发 `foreign_cuda`

- **来源 · 日期**：`hc_deduction` 项目 main agent 在新共享 GPU 服务器上部署 `vllm==0.32.0+cu129` 时发现 · 2026-12-01。
- **背景**：按 `vllm-serve` 的 `references/install.md`（CUDA 12.9 驱动 R575 命令）和 `references/shared-machines.md` 在一台 8× A800 80GB 服务器（系统 `/usr/local/cuda` 指向 CUDA 12.8，`/etc/ld.so.conf.d/` 含系统 CUDA 12.8 库路径）的内存盘根目录 `/dev/shm/.tmp` 安装 `vllm==0.32.0+cu129`、`vllm download-kernels`（`flashinfer-cubin==0.7.0.post1`、`flashinfer-jit-cache==0.7.0.post1+cu129`）并启动 `Qwen/Qwen3.8-27B`。
- **用户原话**：无（为部署自检触发；未要求在项目内改动技能代码）。
- **现场**：
  - `serve.py up qwen38-27b` 返回成功但附带 `"foreign_cuda": ["/usr/local/cuda-12.8/targets/x86_64-linux/lib/libcudart.so.12.8.90"]`。
  - 核对 `/proc/<EngineCore pid>/maps` 确认为 `VLLM::EngineCore` 映射了 `/usr/local/cuda-12.8/targets/x86_64-linux/lib/libcudart.so.12.8.90`。
  - 根因定位在两处代码交互：
    1. `vllm-serve/scripts/serve.py:329-334` 的 `own_cuda()` 只查 `site-packages/nvidia/cu[0-9]*/bin/nvcc`（CUDA 13 工具包布局），在 CUDA 12.9 构建下返回 `None`。
    2. `serve.py:370-372` 在 `cuda` 为 `None` 时执行 `for k in ("CUDA_HOME", "CUDA_PATH", "CUDA_LIB_PATH"): env.pop(k, None)`，把 `CUDA_LIB_PATH` 清空。
    3. 环境内 `site-packages/flashinfer/jit/__init__.py:182-185` 读不到 `CUDA_LIB_PATH` 时回退到硬编码默认路径 `/usr/local/cuda/targets/x86_64-linux/lib/`，若其中存在 `libcudart.so.12` 即以 `RTLD_GLOBAL` 加载。此前在系统 CUDA 为 13.1 的机器上该文件不存在，因此未暴露；在系统 CUDA 为 12.x 的机器上必现。
  - 在部署 profile 的 `env` 中显式设置 `CUDA_LIB_PATH = "<venv>/lib/python3.12/site-packages/nvidia/cuda_runtime/lib"`（指向 `nvidia-cuda-runtime-cu12` 自带的 `libcudart.so.12`）后，`serve.py down` + `serve.py up` 复测 `foreign_cuda` 完全消失。
- **为什么要紧**：在驱动 R575（CUDA 12.9）且系统装有 CUDA 12.x 的共享服务器上，按 `install.md` 装完 `cu129` 后首次 `up` 必然加载系统旧版 `libcudart.so.12` 并报 `foreign_cuda`，与 `SKILL.md` 要求 `up` 无 `foreign_cuda` 的验收标准冲突。
- **方向**：`serve.py` 在 `own_cuda()` 返回 `None`（CUDA 12 构建）时，若环境内存在 `site-packages/nvidia/cuda_runtime/lib/libcudart.so.12`，仍应将 `CUDA_LIB_PATH` 指向该目录（同时保持 `CUDA_HOME` / `CUDA_PATH` 清除）。没拍板。
- **状态**：已修（D20261222-29），未发布：环境里有 pip 装的 CUDA 12 运行库时，`CUDA_LIB_PATH` 指向它。只有单元测试，没有在 CUDA 12.x 的机器上重新起过；重装后在那台服务器上去掉 profile 里的手写变量，`up` 没有 `foreign_cuda` 再关。
