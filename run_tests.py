#!/usr/bin/env python3
"""
统一执行测试用例的脚本
支持多种运行选项，如运行所有测试、指定测试文件、生成报告等
"""

import argparse
import subprocess
import os
import sys
import json
import shutil
from datetime import datetime


def run_command(cmd):
    """执行命令并返回结果"""
    print(f"\n执行命令: {' '.join(cmd)}")
    # 获取当前脚本所在目录作为工作目录
    work_dir = os.path.dirname(os.path.abspath(__file__))
    result = subprocess.run(cmd, capture_output=True, text=True, shell=False, cwd=work_dir)
    print(result.stdout)
    if result.stderr:
        print(f"错误信息: {result.stderr}")
    return result.returncode


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="统一执行测试用例脚本")
    
    # 基本选项
    parser.add_argument("--test-file", "-f", help="指定测试文件或目录")
    parser.add_argument("--test-case", "-c", help="指定测试用例，格式: 文件::类::方法")
    parser.add_argument("--report", action="store_true", help="生成HTML报告")
    parser.add_argument("--json", "-j", action="store_true", help="生成JSON报告")
    parser.add_argument("--headless", action="store_true", help="无头模式运行")
    parser.add_argument("--verbose", "-v", action="store_true", help="详细输出")
    parser.add_argument("--quiet", "-q", action="store_true", help="静默模式")
    parser.add_argument("--allure", action="store_true", help="生成Allure报告")
    parser.add_argument("--clean", action="store_true", help="清理之前的报告")
    parser.add_argument("--capture", help="是否捕获输出，传递给pytest的-capture参数", default="sys")
    
    args = parser.parse_args()
    
    # 清理之前的报告
    if args.clean:
        for dir_name in ["reports", "allure-results", "allure-report"]:
            if os.path.exists(dir_name):
                shutil.rmtree(dir_name)
                print(f"已清理目录: {dir_name}")
        return 0
    
    # 构建命令
    cmd = [sys.executable, "-m", "pytest"]
    
    # 添加测试文件/目录
    if args.test_case:
        cmd.append(args.test_case)
    elif args.test_file:
        cmd.append(args.test_file)
    else:
        cmd.append("tests/test_login.py") #执行单独的用例
    
    # 添加运行选项
    if args.verbose:
        cmd.append("-v")
    elif args.quiet:
        cmd.append("-q")
    
    # 添加捕获输出选项
    cmd.extend(["--capture", args.capture])
    
    # 添加报告选项
    if args.report or args.json:
        report_dir = "reports"
        os.makedirs(report_dir, exist_ok=True)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_file = os.path.join(report_dir, f"report_{timestamp}.html")
        cmd.extend(["--html", report_file, "--self-contained-html"])
    
    # 生成JSON报告
    if args.json:
        json_report_dir = "reports"
        json_report_file = os.path.join(json_report_dir, f"report_{timestamp}.json")
        cmd.extend(["--json-report", "--json-report-file", json_report_file])
    
    # 生成Allure报告
    if args.allure:
        allure_results_dir = "allure-results"
        os.makedirs(allure_results_dir, exist_ok=True)
        cmd.extend(["--alluredir", allure_results_dir])
    
    # 添加无头模式
    if args.headless:
        cmd.extend(["--browser", "chromium", "--headless"])
    
    # 执行命令，失败则重试一次
    returncode = run_command(cmd)
    
    # 如果失败，重新执行一次
    if returncode != 0:
        print("\n=== 测试失败，重新执行一次 ===")
        returncode = run_command(cmd)
    
    # 生成Allure报告
    if args.allure:
        allure_cmd = "allure" if sys.platform == "win32" else "allure"
        try:
            subprocess.run([allure_cmd, "--version"], capture_output=True, text=True, check=True)
            subprocess.run([allure_cmd, "generate", "allure-results", "-o", "allure-report", "--clean"],
                          capture_output=True, text=True)
            print(f"\nAllure报告已生成: allure-report/index.html")
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("\n警告: Allure命令行工具未安装")
    
    return returncode


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
