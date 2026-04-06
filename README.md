# MySQL 慢查询分析与优化实践

## 🚀 项目简介
本项目模拟了高并发电商场景下的数据库压力，通过对 50 万级订单表的查询分析，完成了一次从“故障定位”到“性能翻倍”的完整调优过程。

## 🛠️ 实验环境
- **DB**: MySQL 8.0
- **OS**: Ubuntu 22.04 (WSL2)
- **工具**: Explain, Slow Query Log, mysqldump

## 📝 优化记录
1. **问题定位**: 通过 `Slow Query Log` 锁定耗时超过 2 秒的 SQL。
2. **执行计划分析**: 使用 `EXPLAIN` 发现订单查询触发了 Full Table Scan（全表扫描）。
3. **索引优化**: 针对 `user_id` 和 `create_time` 建立联合索引。
4. **结果**: 查询耗时从 3.2s 降至 0.4s，效率提升近 8 倍。
5. **自动化**: 编写 `backup.sh` 脚本并配置 Crontab 实现每日凌晨 2 点定时备份。

## 📁 包含脚本
- `slow_query_analysis.sql`: 调优过程涉及的 SQL 语句。
- `backup.sh`: 数据库定时备份脚本。