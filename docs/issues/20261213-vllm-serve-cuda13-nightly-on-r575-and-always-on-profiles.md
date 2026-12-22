# vllm-serve：只有 CUDA 13 开发版认识的新模型，在 R575 驱动的共享机上起不来；常驻 profile 没有不自停的写法

- **来源 · 日期**：`hc_deduction` 项目 main agent 在两台共享服务器（8× A800、8× H200，驱动都是 575.57）上部署 Qwen/Qwen4-35B-A3B 时遇到 · 2026-12-13。
- **背景**：模型要 vLLM ≥ 0.36，当时只有开发版（nightly `926d5b192`，`0.35.0rc1.dev879`）认识，而开发版只出 cu132 的包；vLLM 0.33 起不再出 cu129 的包。机器上另有一份 vLLM 0.32.0（cu129）在为一个常驻 demo 服务，不能动。部署按 `references/install.md` 与 `references/shared-machines.md` 走，没有 root。
- **用户原话**：无（部署时遇到；用户 2026-12-13 要求「vllm尽量用最新版的」「根据官方最佳实践来调优」）。
- **现场**：
  1. `install.md` 没有「驱动比 vLLM 要的 CUDA 老」这条路。可行的做法是解包 NVIDIA 的用户态前向兼容库 `cuda-compat-13-1`（590.48.01，不安装），放在 `LD_LIBRARY_PATH` 最前；实测 13.0、13.1 的 compat libcuda 在 R575 上能初始化，13.2（595.x）返回 803。NVIDIA 官方不把 R575（New Feature Branch）列为前向兼容的支持对象。
  2. profile 里写的 `LD_LIBRARY_PATH` 会整个替换 `serve.py` 自己拼的那份（`serve.py:360-361` 先 pop 再按 profile 的值走），所以 profile 得把 `serve.py` 的两项（它的 cuda-links 目录，名字是环境路径的哈希；工具包的 `lib`）原样抄进去再加 compat 目录。环境一换路径，哈希就变，profile 静默失效。
  3. 用哪个 vllm 只能由调用方的 `VLLM_SERVE_VLLM` 决定（`serve.py:308-310`），profile 不能指定。一台机上两份 vLLM 并存时，只好给新模型另写一个 `env.sh` 包一层，每次 `up` 都得走它；漏走一次就用错了 vLLM。
  4. `idle_minutes` 必须大于 0（`serve.py` 头部说明），常驻的 demo 接口只能靠外面再挂一个每 5 分钟发一次请求的保活进程。
- **为什么要紧**：新模型发布后的头几周，正是只能靠开发版、而驱动又没升的时候；按技能的文档走不通，每个项目各自摸索，profile 还容易在环境更新后静默失效。常驻服务的保活脚本也是每个项目各写一份。
- **方向**（没拍板）：`install.md` 加一节「驱动老于构建要的 CUDA」：先建议升驱动，其次给出前向兼容库的做法和它的边界（哪些小版本实测可用、官方不支持）；`serve.py` 让 profile 的 `LD_LIBRARY_PATH` 追加在自己拼的那份前面而不是替换，或提供 `ld_library_path_prepend`；profile 可以写 `vllm = "<可执行文件>"`；`idle_minutes = 0` 表示不自停。调优的参考里写明从官方配方的值开始，硬件做不到的项逐条写明原因（用户 2026-12-13：「默认就是按照官方的推荐值或者官方的默认值」）。
- **状态**：open
