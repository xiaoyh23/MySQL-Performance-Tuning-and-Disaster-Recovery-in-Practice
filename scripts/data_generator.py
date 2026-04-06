import mysql.connector
import random
import time

# 配置数据库连接
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'rmwsrmws',
    'database': 'test_db1',
    'auth_plugin': 'mysql_native_password' # 确保兼容性
}

try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # 1. 建表（增加索引优化查询）
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT,
            order_amount DECIMAL(10,2),
            order_date DATE
            
        )
    ''')

    # 2. 准备数据插入
    total_records = 500000
    batch_size = 5000  # 每组插入5000条，兼顾内存和速度
    start_time = time.time()

    print(f"开始生成并插入 {total_records} 条数据...")

    batch_data = []
    for i in range(1, total_records + 1):
        user_id = random.randint(1, 10000)
        amount = round(random.uniform(10, 5000), 2)
        # 优化日期生成逻辑
        year = random.choice([2024, 2025, 2026])
        date = f"{year}-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
        
        batch_data.append((user_id, amount, date))

        # 当达到批次大小或到最后一条记录时，执行插入
        if i % batch_size == 0 or i == total_records:
            sql = "INSERT INTO orders (user_id, order_amount, order_date) VALUES (%s, %s, %s)"
            cursor.executemany(sql, batch_data)
            conn.commit()
            batch_data = [] # 清空列表释放内存
            
            elapsed = time.time() - start_time
            print(f"进度: {i}/{total_records} | 已用时: {elapsed:.2f}秒")

    end_time = time.time()
    print(f"\n 插入完成！总耗时: {end_time - start_time:.2f} 秒")

except mysql.connector.Error as err:
    print(f"数据库错误: {err}")
finally:
    if 'cursor' in locals(): cursor.close()
    if 'conn' in locals(): conn.close()