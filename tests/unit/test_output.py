# coding: utf-8
"""
测试数据输出功能
验证打印、CSV和MySQL输出是否正常工作
"""

import pandas as pd
from data_output import DataOutput, print_data, save_to_csv, save_to_mysql, save_all


def test_basic_output():
    """测试基本输出功能"""
    print("\n" + "="*80)
    print("测试1: 基本输出功能")
    print("="*80)
    
    # 创建测试数据
    test_data = pd.DataFrame({
        'stock_code': ['600000.SH', '000001.SZ', '000300.SH'],
        'stock_name': ['浦发银行', '平安银行', '沪深300'],
        'close_price': [10.5, 15.8, 3500.0],
        'volume': [1000000, 2000000, 500000],
        'amount': [10500000.0, 31600000.0, 1750000000.0]
    })
    
    # 创建输出对象
    output = DataOutput()
    
    # 测试打印
    print("\n1.1 测试打印到屏幕:")
    success = output.output(test_data, output_type='print', title='测试数据')
    print(f"结果: {'成功' if success else '失败'}")
    
    return success


def test_csv_output():
    """测试CSV输出"""
    print("\n" + "="*80)
    print("测试2: CSV输出功能")
    print("="*80)
    
    test_data = pd.DataFrame({
        'date': pd.date_range('2024-01-01', periods=5),
        'value': [100, 105, 103, 108, 110]
    })
    
    output = DataOutput()
    
    print("\n2.1 测试保存到CSV:")
    success = output.output(
        test_data,
        output_type='csv',
        filename='test_csv_output'
    )
    print(f"结果: {'成功' if success else '失败'}")
    
    return success


def test_mysql_output():
    """测试MySQL输出"""
    print("\n" + "="*80)
    print("测试3: MySQL输出功能")
    print("="*80)
    
    test_data = pd.DataFrame({
        'id': [1, 2, 3],
        'name': ['测试1', '测试2', '测试3'],
        'value': [100, 200, 300]
    })
    
    output = DataOutput()
    
    print("\n3.1 测试保存到MySQL:")
    try:
        success = output.output(
            test_data,
            output_type='mysql',
            table_name='test_output'
        )
        print(f"结果: {'成功' if success else '失败'}")
        return success
    except Exception as e:
        print(f"结果: 失败 - {e}")
        print("提示: 请确保MySQL配置正确且数据库可访问")
        return False


def test_all_output():
    """测试全部输出"""
    print("\n" + "="*80)
    print("测试4: 全部输出功能")
    print("="*80)
    
    test_data = pd.DataFrame({
        'stock_code': ['600000.SH', '000001.SZ'],
        'date': ['2024-01-01', '2024-01-01'],
        'close': [10.5, 15.8]
    })
    
    output = DataOutput()
    
    print("\n4.1 测试同时输出到所有目标:")
    try:
        success = output.output(
            test_data,
            output_type='all',
            filename='test_all_output',
            table_name='test_all_output',
            title='完整测试'
        )
        print(f"结果: {'成功' if success else '失败'}")
        return success
    except Exception as e:
        print(f"结果: 部分失败 - {e}")
        return False


def test_convenience_functions():
    """测试便捷函数"""
    print("\n" + "="*80)
    print("测试5: 便捷函数")
    print("="*80)
    
    test_data = pd.DataFrame({
        'x': [1, 2, 3],
        'y': [4, 5, 6]
    })
    
    print("\n5.1 测试 print_data():")
    success1 = print_data(test_data, title='便捷函数测试')
    
    print("\n5.2 测试 save_to_csv():")
    success2 = save_to_csv(test_data, filename='test_convenience')
    
    print(f"\n结果: {'全部成功' if (success1 and success2) else '部分失败'}")
    
    return success1 and success2


def test_dict_data():
    """测试字典数据转换"""
    print("\n" + "="*80)
    print("测试6: 字典数据转换")
    print("="*80)
    
    # 模拟xtdata返回的数据格式
    test_data = {
        '600000.SH': pd.DataFrame({
            'date': ['2024-01-01', '2024-01-02'],
            'close': [10.5, 10.6]
        }),
        '000001.SZ': pd.DataFrame({
            'date': ['2024-01-01', '2024-01-02'],
            'close': [15.8, 15.9]
        })
    }
    
    output = DataOutput()
    
    print("\n6.1 测试嵌套字典转换:")
    success = output.output(
        test_data,
        output_type='print',
        title='字典数据测试'
    )
    print(f"结果: {'成功' if success else '失败'}")
    
    return success


def test_max_rows():
    """测试最大行数限制"""
    print("\n" + "="*80)
    print("测试7: 最大行数限制")
    print("="*80)
    
    # 创建大量数据
    test_data = pd.DataFrame({
        'index': range(100),
        'value': range(100, 200)
    })
    
    output = DataOutput()
    
    print("\n7.1 测试限制显示10行:")
    success = output.output(
        test_data,
        output_type='print',
        title='大数据测试（限制10行）',
        max_rows=10
    )
    print(f"结果: {'成功' if success else '失败'}")
    
    return success


def run_all_tests():
    """运行所有测试"""
    print("\n" + "="*80)
    print("数据输出功能测试套件")
    print("="*80)
    
    tests = [
        ("基本输出功能", test_basic_output),
        ("CSV输出功能", test_csv_output),
        ("MySQL输出功能", test_mysql_output),
        ("全部输出功能", test_all_output),
        ("便捷函数", test_convenience_functions),
        ("字典数据转换", test_dict_data),
        ("最大行数限制", test_max_rows),
    ]
    
    results = {}
    
    for name, test_func in tests:
        try:
            success = test_func()
            results[name] = success
        except Exception as e:
            print(f"\n✗ 测试 '{name}' 执行异常: {e}")
            results[name] = False
    
    # 输出测试总结
    print("\n" + "="*80)
    print("测试总结")
    print("="*80)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    print(f"总计: {total} 个测试")
    print(f"通过: {passed} 个")
    print(f"失败: {total - passed} 个")
    print()
    
    for name, success in results.items():
        status = "✓ 通过" if success else "✗ 失败"
        print(f"  {status} - {name}")
    
    print("="*80)
    
    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
