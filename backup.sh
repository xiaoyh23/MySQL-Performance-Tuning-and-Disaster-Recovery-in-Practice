#!/bin/bash

# 配置信息
DB_USER="root"
DB_PASS="rmwsrmws"
DB_NAME="test_db1"
BACKUP_DIR="./backups"
DATE=$(date +%Y%m%d_%H%M%S)

# 创建备份目录
mkdir -p $BACKUP_DIR

# 执行备份 (使用 mysqldump)
echo "开始备份数据库: $DB_NAME..."
mysqldump -u$DB_USER -p$DB_PASS $DB_NAME > $BACKUP_DIR/${DB_NAME}_$DATE.sql

# 检查是否成功
if [ $? -eq 0 ]; then
    echo "备份成功: ${DB_NAME}_$DATE.sql"
    # 删除 7 天前的旧备份，节省空间
    find $BACKUP_DIR -mtime +7 -name "*.sql" -exec rm -rf {} \;
else
    echo "备份失败，请检查数据库配置。"
fi