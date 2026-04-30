"""
Task Scheduler Application
A flexible task scheduling application with recurring tasks
"""

import schedule
import time
import threading
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Callable, Optional, Any
import logging
from pathlib import Path

class Task:
    """
    任务类 - 表示一个计划任务
    负责管理任务的属性、调度和执行状态
    """

    def __init__(self, task_id: str, name: str, func: Callable, args: tuple = (),
                 kwargs: dict = None, schedule_config: dict = None):
        """
        初始化任务对象

        参数：
            task_id (str): 任务的唯一标识符
            name (str): 任务的可读名称
            func (Callable): 要执行的函数
            args (tuple): 传递给函数的位置参数
            kwargs (dict): 传递给函数的关键字参数
            schedule_config (dict): 调度配置，包含间隔和时间单位
        """
        self.task_id = task_id
        self.name = name
        self.func = func
        self.args = args
        self.kwargs = kwargs or {}
        self.schedule_config = schedule_config or {}
        self.created_at = datetime.now()
        self.last_run = None
        self.run_count = 0
        self.enabled = True

    def to_dict(self) -> dict:
        """
        将任务转换为字典用于序列化

        返回：
            dict: 包含任务所有属性的字典，可用于JSON保存
        """
        return {
            'task_id': self.task_id,
            'name': self.name,
            'args': self.args,
            'kwargs': self.kwargs,
            'schedule_config': self.schedule_config,
            'created_at': self.created_at.isoformat(),
            'last_run': self.last_run.isoformat() if self.last_run else None,
            'run_count': self.run_count,
            'enabled': self.enabled
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """
        从字典创建任务对象

        参数：
            data (dict): 包含任务数据的字典

        返回：
            Task: 任务对象实例
        """
        task = cls(
            task_id=data['task_id'],
            name=data['name'],
            func=None,  # Function not serializable
            args=tuple(data['args']),
            kwargs=data['kwargs'],
            schedule_config=data['schedule_config']
        )
        task.created_at = datetime.fromisoformat(data['created_at'])
        task.last_run = datetime.fromisoformat(data['last_run']) if data['last_run'] else None
        task.run_count = data['run_count']
        task.enabled = data['enabled']
        return task

class TaskScheduler:
    """
    任务调度器应用程序主类
    提供完整的任务调度功能，包括任务创建、调度、执行和管理
    """

    def __init__(self, config_file: str = "scheduler_config.json"):
        """
        初始化任务调度器

        参数：
            config_file (str): 配置文件路径，用于保存和加载任务
        """
        self.config_file = config_file
        self.tasks: Dict[str, Task] = {}
        self.running = False
        self.scheduler_thread = None
        self.task_functions: Dict[str, Callable] = {}

        # 设置日志记录
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('scheduler.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

        # 加载已存在的任务
        self.load_tasks()

    def register_task_function(self, task_type: str, func: Callable):
        """
        注册任务函数，用于执行特定类型的任务

        参数：
            task_type (str): 任务类型标识符
            func (Callable): 要执行的任务函数
        """
        self.task_functions[task_type] = func
        self.logger.info(f"Registered task function: {task_type}")

    def create_task(self, task_id: str, name: str, task_type: str,
                   schedule_config: dict, args: tuple = (),
                   kwargs: dict = None) -> bool:
        """
        创建并调度一个新任务

        参数：
            task_id (str): 任务的唯一标识符
            name (str): 任务名称
            task_type (str): 任务类型，必须是已注册的任务类型
            schedule_config (dict): 调度配置，包含间隔和时间单位
            args (tuple): 传递给任务函数的位置参数
            kwargs (dict): 传递给任务函数的关键字参数

        返回：
            bool: 创建成功返回True，失败返回False
        """
        if task_id in self.tasks:
            self.logger.error(f"Task {task_id} already exists")
            return False

        if task_type not in self.task_functions:
            self.logger.error(f"Task function {task_type} not registered")
            return False

        # Create task
        task = Task(
            task_id=task_id,
            name=name,
            func=self.task_functions[task_type],
            args=args,
            kwargs=kwargs or {},
            schedule_config=schedule_config
        )

        # Schedule task
        if not self._schedule_task(task):
            self.logger.error(f"Failed to schedule task {task_id}")
            return False

        self.tasks[task_id] = task
        self.logger.info(f"Created task: {name} ({task_id})")
        self.save_tasks()
        return True

    def _schedule_task(self, task: Task) -> bool:
        """
        使用schedule库调度单个任务

        参数：
            task (Task): 要调度的任务对象

        返回：
            bool: 调度成功返回True，失败返回False
        """
        try:
            schedule_config = task.schedule_config
            interval = schedule_config.get('interval', 1)
            unit = schedule_config.get('unit', 'minutes')

            # Schedule the task
            if unit == 'seconds':
                schedule.every(interval).seconds.do(self._execute_task, task)
            elif unit == 'minutes':
                schedule.every(interval).minutes.do(self._execute_task, task)
            elif unit == 'hours':
                schedule.every(interval).hours.do(self._execute_task, task)
            elif unit == 'days':
                schedule.every(interval).days.do(self._execute_task, task)
            elif unit == 'weeks':
                schedule.every(interval).weeks.do(self._execute_task, task)
            else:
                self.logger.error(f"Invalid time unit: {unit}")
                return False

            return True
        except Exception as e:
            self.logger.error(f"Error scheduling task: {e}")
            return False

    def _execute_task(self, task: Task):
        """
        执行任务

        参数：
            task (Task): 要执行的任务对象
        """
        if not task.enabled:
            return

        try:
            self.logger.info(f"Executing task: {task.name}")
            task.last_run = datetime.now()
            task.run_count += 1

            # Execute the task function
            result = task.func(*task.args, **task.kwargs)

            self.logger.info(f"Task {task.name} completed successfully")

        except Exception as e:
            self.logger.error(f"Error executing task {task.name}: {e}")

    def start(self):
        """
        启动调度器

        在后台线程中运行调度器循环
        """
        if self.running:
            self.logger.warning("Scheduler is already running")
            return

        self.running = True
        self.scheduler_thread = threading.Thread(target=self._run_scheduler, daemon=True)
        self.scheduler_thread.start()
        self.logger.info("Task scheduler started")

    def stop(self):
        """
        停止调度器

        优雅地停止调度器，等待线程结束
        """
        if not self.running:
            return

        self.running = False
        if self.scheduler_thread:
            self.scheduler_thread.join()
        self.logger.info("Task scheduler stopped")

    def _run_scheduler(self):
        """
        运行调度器主循环

        在后台线程中持续运行，检查待执行的任务
        """
        while self.running:
            schedule.run_pending()
            time.sleep(1)

    def add_task(self, task_id: str, name: str, task_type: str,
                schedule_config: dict, args: tuple = (),
                kwargs: dict = None) -> bool:
        """
        添加一个新任务

        这是create_task的别名方法

        参数：
            task_id (str): 任务的唯一标识符
            name (str): 任务名称
            task_type (str): 任务类型
            schedule_config (dict): 调度配置
            args (tuple): 位置参数
            kwargs (dict): 关键字参数

        返回：
            bool: 添加成功返回True，失败返回False
        """
        return self.create_task(task_id, name, task_type, schedule_config, args, kwargs)

    def remove_task(self, task_id: str) -> bool:
        """
        移除一个任务

        从调度器和任务列表中移除指定任务

        参数：
            task_id (str): 要移除的任务ID

        返回：
            bool: 移除成功返回True，失败返回False
        """
        if task_id not in self.tasks:
            return False

        # Clear from schedule
        schedule.clear(task_id)

        del self.tasks[task_id]
        self.logger.info(f"Removed task: {task_id}")
        self.save_tasks()
        return True

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        根据ID获取任务

        参数：
            task_id (str): 任务ID

        返回：
            Optional[Task]: 任务对象，如果不存在返回None
        """
        return self.tasks.get(task_id)

    def list_tasks(self) -> List[Dict]:
        """
        列出所有任务

        返回：
            List[Dict]: 任务字典列表，每个任务包含完整的任务信息
        """
        return [task.to_dict() for task in self.tasks.values()]

    def enable_task(self, task_id: str) -> bool:
        """
        启用一个任务

        参数：
            task_id (str): 任务ID

        返回：
            bool: 启用成功返回True，失败返回False
        """
        task = self.get_task(task_id)
        if task:
            task.enabled = True
            self.logger.info(f"Enabled task: {task_id}")
            self.save_tasks()
            return True
        return False

    def disable_task(self, task_id: str) -> bool:
        """
        禁用一个任务

        参数：
            task_id (str): 任务ID

        返回：
            bool: 禁用成功返回True，失败返回False
        """
        task = self.get_task(task_id)
        if task:
            task.enabled = False
            self.logger.info(f"Disabled task: {task_id}")
            self.save_tasks()
            return True
        return False

    def save_tasks(self):
        """
        保存任务到配置文件

        将所有任务序列化并保存到JSON文件
        """
        try:
            tasks_data = {
                task_id: task.to_dict() for task_id, task in self.tasks.items()
            }

            with open(self.config_file, 'w') as f:
                json.dump(tasks_data, f, indent=2)
        except Exception as e:
            self.logger.error(f"Error saving tasks: {e}")

    def load_tasks(self):
        """
        从配置文件加载任务

        从JSON文件加载任务数据，并重新注册任务函数
        """
        if not os.path.exists(self.config_file):
            return

        try:
            with open(self.config_file, 'r') as f:
                tasks_data = json.load(f)

            # Note: Functions are not serializable, so we need to register them again
            self.tasks = {}
            for task_id, task_data in tasks_data.items():
                task = Task.from_dict(task_data)
                self.tasks[task_id] = task

            # Reschedule tasks
            for task in self.tasks.values():
                if task.enabled:
                    self._schedule_task(task)

            self.logger.info(f"Loaded {len(self.tasks)} tasks")
        except Exception as e:
            self.logger.error(f"Error loading tasks: {e}")

# 示例任务函数
def send_email(recipient: str, subject: str, body: str):
    """
    示例任务函数：发送邮件
    模拟发送邮件的功能
    """
    print(f"Sending email to {recipient}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    print("Email sent successfully!")

def backup_database(db_name: str, backup_dir: str):
    """
    示例任务函数：备份数据库
    模拟数据库备份过程
    """
    print(f"Starting backup of database: {db_name}")
    print(f"Backup directory: {backup_dir}")
    # Simulate backup process
    time.sleep(2)
    print("Database backup completed!")

def generate_report(report_type: str, output_dir: str):
    """
    示例任务函数：生成报告
    模拟生成不同类型的报告
    """
    print(f"Generating {report_type} report...")
    print(f"Output directory: {output_dir}")
    # Simulate report generation
    time.sleep(3)
    print("Report generated successfully!")

def cleanup_files(directory: str, older_than_days: int = 30):
    """
    示例任务函数：清理旧文件
    模拟删除指定天数前的文件
    """
    print(f"Cleaning up files older than {older_than_days} days in {directory}")
    # Simulate file cleanup
    time.sleep(1)
    print("Cleanup completed!")

def main():
    """
    主应用程序入口点
    演示任务调度器的完整使用流程
    """
    print("=== Task Scheduler Application ===")

    # Create scheduler
    scheduler = TaskScheduler()

    # Register task functions
    scheduler.register_task_function('send_email', send_email)
    scheduler.register_task_function('backup_database', backup_database)
    scheduler.register_task_function('generate_report', generate_report)
    scheduler.register_task_function('cleanup_files', cleanup_files)

    # Create some example tasks
    print("\nCreating example tasks...")

    # Email task - runs every hour
    scheduler.add_task(
        task_id="email_report",
        name="Daily Email Report",
        task_type="send_email",
        schedule_config={"interval": 1, "unit": "hours"},
        args=("admin@example.com", "Daily Report", "This is your daily report."),
        kwargs={"subject": "Daily Report", "body": "This is your daily report."}
    )

    # Database backup - runs daily at 2 AM
    scheduler.add_task(
        task_id="db_backup",
        name="Database Backup",
        task_type="backup_database",
        schedule_config={"interval": 1, "unit": "days"},
        args=("production_db", "/backups")
    )

    # Report generation - runs every 6 hours
    scheduler.add_task(
        task_id="sales_report",
        name="Sales Report",
        task_type="generate_report",
        schedule_config={"interval": 6, "unit": "hours"},
        args=("sales", "/reports")
    )

    # File cleanup - runs daily
    scheduler.add_task(
        task_id="temp_cleanup",
        name="Temporary Files Cleanup",
        task_type="cleanup_files",
        schedule_config={"interval": 1, "unit": "days"},
        args=("/tmp", 7)
    )

    # Start the scheduler
    print("\nStarting task scheduler...")
    scheduler.start()

    try:
        # Keep the program running
        while True:
            time.sleep(60)  # Check every minute

            # Display current status
            tasks = scheduler.list_tasks()
            print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Task Status:")
            for task in tasks:
                status = "Enabled" if task['enabled'] else "Disabled"
                print(f"  {task['name']} ({status}) - Runs every {task['schedule_config']['interval']} {task['schedule_config']['unit']}")
                print(f"    Last run: {task['last_run'] or 'Never'}")
                print(f"    Run count: {task['run_count']}")

    except KeyboardInterrupt:
        print("\nStopping scheduler...")
        scheduler.stop()
        print("Scheduler stopped gracefully.")

if __name__ == "__main__":
    main()