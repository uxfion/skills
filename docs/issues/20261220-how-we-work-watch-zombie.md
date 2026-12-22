# how-we-work：watch.py 等待僵尸子进程退出时可能一直等下去

- **来源 · 日期**　疾病风险预测研究项目，main agent 核对本地试跑，2026-12-20。
- **背景**　在同一个非交互 bash 调用中用 setsid nohup 启动后台任务，记录 PID，最后以前台命令运行 watch.py wait，监控 exits。
- **用户原话**　无。
- **现场**　试跑日志和运行记录已结束，ps 显示被监控子进程状态 Zs，父进程为执行 watch.py 的 uv 包装进程。监控没有报退出。scripts/watch.py:315 的 alive 只查 os.kill(pid, 0)，尚未被回收的僵尸进程仍能通过。终止这条等待后该 PID 消失。
- **为什么要紧**　父进程等监控退出，监控等僵尸进程消失。仅用 exits 时无法自动恢复会话。
- **方向**　没拍板。Linux 本机可检查进程状态 Z。项目已把正式任务与等待器放到不同 shell 调用，另查结果文件是否停滞。
- **状态**　已修（D20261222-25，`how-we-work/scripts/watch.py` 的 `alive` 和远端那一行，测试 `Exits`），未发布；重装后关。
