#自动化性能对比脚本（全表扫描与B+树查找的区别）

import mysql.connector
import time

db_config = {
    'host': 'localhost', 'user': 'root', 'password': 'rmwsrmws', 'database': 'test_db1'
}

def run_test(label):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    
    start_time = time.time()
    # 模拟 100 次随机查询，对比平均耗时
    for _ in range(100):
        import random
        uid = random.randint(1, 10000)
        cursor.execute(f"SELECT * FROM orders WHERE user_id = {uid}")
        cursor.fetchall()
        
    duration = time.time() - start_time
    print(f"[{label}] 执行 100 次查询总耗时: {duration:.4f} 秒")
    cursor.close()
    conn.close()
    return duration

# --- 开始实验 ---
try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # 1. 先确保没有索引（全表扫描模式）
    print("正在删除索引以测试『全表扫描』...")
    try:
        cursor.execute("DROP INDEX idx_user_id ON orders")
    except:
        pass # 如果本来就没有索引，忽略报错
    
    time_no_index = run_test("无索引 - 全表扫描")

    # 2. 加上索引（B+树查找模式）
    print("\n正在创建索引以测试『B+树查找』...")
    cursor.execute("CREATE INDEX idx_user_id ON orders(user_id)")
    
    time_with_index = run_test("有索引 - B+树查找")

    # 3. 结果汇总
    improvement = time_no_index / time_with_index
    print(f"\n🚀 性能提升了约 {improvement:.1f} 倍！")

except Exception as e:
    print(f"实验出错: {e}")
