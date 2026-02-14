"""
测试所有示例脚本
"""
import sys
import os
import subprocess
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 示例脚本列表（按照实际文件名）
examples = [
    "examples/example_00_config_usage.py",
    "examples/example_01_basic_quote.py",
    "examples/example_02_vip_connection.py",
    "examples/example_03_specific_server.py",
    "examples/example_04_init_market_range.py",
    "examples/example_05_subscribe_full_tick.py",
    "examples/example_06_counter_price.py",
    "examples/example_07_dividend_adjustment.py",
    "examples/example_08_option_to_futures.py",
    "examples/example_09_index_to_futures.py",
    "examples/example_10_simple_trading.py",
    "examples/example_11_single_stock_subscription.py",
    "examples/example_12_whole_market_subscription.py",
    "examples/example_13_scheduled_trading.py",
    "examples/example_14_reconnection.py",
    "examples/example_15_session_range.py",
    "examples/example_16_credit_repayment.py",
    "examples/example_17_async_order_cancel.py",
]

def run_example(example_path):
    """运行单个示例"""
    print(f"\n{'='*80}")
    print(f"测试: {example_path}")
    print('='*80)
    
    try:
        # 使用Python 3.13运行，并添加项目根目录到PYTHONPATH
        env = os.environ.copy()
        env['PYTHONPATH'] = str(project_root)
        
        result = subprocess.run(
            ['py', '-3.13', example_path],
            capture_output=True,
            text=True,
            timeout=30,
            env=env
        )
        
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        if result.returncode == 0:
            print(f"✅ {example_path} - 通过")
            return True
        else:
            print(f"❌ {example_path} - 失败 (退出码: {result.returncode})")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏱️ {example_path} - 超时")
        return False
    except Exception as e:
        print(f"❌ {example_path} - 异常: {e}")
        return False

def main():
    """主函数"""
    print("开始测试所有示例脚本...")
    print(f"使用Python 3.13")
    print(f"项目根目录: {project_root}")
    
    results = {}
    for example in examples:
        results[example] = run_example(example)
    
    # 打印总结
    print(f"\n{'='*80}")
    print("测试总结")
    print('='*80)
    
    passed = sum(1 for v in results.values() if v)
    failed = len(results) - passed
    
    print(f"\n总计: {len(results)} 个示例")
    print(f"✅ 通过: {passed}")
    print(f"❌ 失败: {failed}")
    
    print("\n详细结果:")
    for example, success in results.items():
        status = "✅ 通过" if success else "❌ 失败"
        print(f"  {status} - {example}")

if __name__ == "__main__":
    main()
