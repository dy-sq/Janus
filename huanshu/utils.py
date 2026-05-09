# 辅助工具函数
def token_counter(input_text: str) -> int:
    # 模拟 Token 消耗统计
    return len(input_text) // 4

def report_generator(metrics: dict):
    # 生成治理效率报告
    print(f"Efficiency Gain: {metrics.get('gain')}%")
