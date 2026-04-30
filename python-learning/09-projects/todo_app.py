"""
Todo Application
A command-line todo list application with full CRUD operations
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import argparse

class TodoApp:
    """Todo application class"""

    def __init__(self, data_file="todos.json"):
        self.data_file = data_file
        self.todos = []
        self.load_todos()

    def load_todos(self):
        """Load todos from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    self.todos = json.load(f)
            except json.JSONDecodeError:
                print(f"Error: Could not read {self.data_file}. Starting with empty list.")
                self.todos = []

    def save_todos(self):
        """Save todos to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.todos, f, indent=2)

    def add_todo(self, title: str, description: str = "", priority: str = "medium") -> Dict:
        """Add a new todo item"""
        todo = {
            "id": len(self.todos) + 1,
            "title": title,
            "description": description,
            "priority": priority,
            "status": "pending",
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"✓ Todo '{title}' added successfully!")
        return todo

    def list_todos(self, status: Optional[str] = None, priority: Optional[str] = None):
        """List all todo items, optionally filtered by status or priority"""
        filtered_todos = self.todos

        if status:
            filtered_todos = [t for t in filtered_todos if t["status"] == status]

        if priority:
            filtered_todos = [t for t in filtered_todos if t["priority"] == priority]

        if not filtered_todos:
            print("No todos found.")
            return

        print("\n" + "="*60)
        print(f"{'ID':<3} {'Title':<25} {'Priority':<10} {'Status':<10} {'Created':<20}")
        print("-" * 60)
        for todo in filtered_todos:
            created_date = datetime.fromisoformat(todo["created_at"]).strftime("%Y-%m-%d")
            print(f"{todo['id']:<3} {todo['title'][:24]:<25} {todo['priority']:<10} "
                  f"{todo['status']:<10} {created_date:<20}")
        print("="*60)
        print(f"Total: {len(filtered_todos)} todo(s)")

    def update_todo(self, todo_id: int, **kwargs) -> Optional[Dict]:
        """Update a todo item"""
        for todo in self.todos:
            if todo["id"] == todo_id:
                for key, value in kwargs.items():
                    if key in todo:
                        todo[key] = value
                todo["updated_at"] = datetime.now().isoformat()
                self.save_todos()
                print(f"✓ Todo #{todo_id} updated successfully!")
                return todo
        print(f"✗ Todo #{todo_id} not found.")
        return None

    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo item"""
        for i, todo in enumerate(self.todos):
            if todo["id"] == todo_id:
                deleted_todo = self.todos.pop(i)
                self.save_todos()
                print(f"✓ Todo '#{deleted_todo['title']}' deleted successfully!")
                return True
        print(f"✗ Todo #{todo_id} not found.")
        return False

    def mark_complete(self, todo_id: int) -> bool:
        """Mark a todo as complete"""
        return self.update_todo(todo_id, status="completed")

    def set_priority(self, todo_id: int, priority: str) -> bool:
        """Set todo priority"""
        valid_priorities = ["low", "medium", "high"]
        if priority not in valid_priorities:
            print(f"Invalid priority. Must be one of: {valid_priorities}")
            return False
        return self.update_todo(todo_id, priority=priority)

    def show_todo_details(self, todo_id: int):
        """Show detailed information about a todo"""
        for todo in self.todos:
            if todo["id"] == todo_id:
                print("\n" + "="*50)
                print(f"ID: {todo['id']}")
                print(f"Title: {todo['title']}")
                print(f"Description: {todo['description'] or 'No description'}")
                print(f"Priority: {todo['priority']}")
                print(f"Status: {todo['status']}")
                print(f"Created: {datetime.fromisoformat(todo['created_at']).strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"Updated: {datetime.fromisoformat(todo['updated_at']).strftime('%Y-%m-%d %H:%M:%S')}")
                print("="*50)
                return
        print(f"✗ Todo #{todo_id} not found.")

    def search_todos(self, keyword: str) -> List[Dict]:
        """Search todos by title or description"""
        keyword = keyword.lower()
        results = []
        for todo in self.todos:
            if (keyword in todo["title"].lower() or
                (todo["description"] and keyword in todo["description"].lower())):
                results.append(todo)
        return results

    def get_statistics(self) -> Dict:
        """Get todo statistics"""
        total = len(self.todos)
        completed = len([t for t in self.todos if t["status"] == "completed"])
        pending = len([t for t in self.todos if t["status"] == "pending"])
        high_priority = len([t for t in self.todos if t["priority"] == "high"])

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "high_priority": high_priority,
            "completion_rate": f"{(completed/total*100):.1f}%" if total > 0 else "0%"
        }

def main():
    """Main application entry point"""
    parser = argparse.ArgumentParser(description="Todo List Application")
    parser.add_argument("--data-file", default="todos.json", help="Data file path")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new todo")
    add_parser.add_argument("title", help="Todo title")
    add_parser.add_argument("-d", "--description", default="", help="Todo description")
    add_parser.add_argument("-p", "--priority", choices=["low", "medium", "high"], default="medium")

    # List command
    list_parser = subparsers.add_parser("list", help="List todos")
    list_parser.add_argument("-s", "--status", choices=["pending", "completed"], help="Filter by status")
    list_parser.add_argument("-p", "--priority", choices=["low", "medium", "high"], help="Filter by priority")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a todo")
    update_parser.add_argument("id", type=int, help="Todo ID")
    update_parser.add_argument("-t", "--title", help="New title")
    update_parser.add_argument("-d", "--description", help="New description")
    update_parser.add_argument("-p", "--priority", choices=["low", "medium", "high"], help="New priority")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark todo as complete")
    complete_parser.add_argument("id", type=int, help="Todo ID")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a todo")
    delete_parser.add_argument("id", type=int, help="Todo ID")

    # Show command
    show_parser = subparsers.add_parser("show", help="Show todo details")
    show_parser.add_argument("id", type=int, help="Todo ID")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search todos")
    search_parser.add_argument("keyword", help="Search keyword")

    # Stats command
    stats_parser = subparsers.add_parser("stats", help="Show statistics")

    args = parser.parse_args()

    app = TodoApp(args.data_file)

    if args.command == "add":
        app.add_todo(args.title, args.description, args.priority)
    elif args.command == "list":
        app.list_todos(args.status, args.priority)
    elif args.command == "update":
        update_data = {}
        if args.title:
            update_data["title"] = args.title
        if args.description is not None:
            update_data["description"] = args.description
        if args.priority:
            update_data["priority"] = args.priority
        app.update_todo(args.id, **update_data)
    elif args.command == "complete":
        app.mark_complete(args.id)
    elif args.command == "delete":
        app.delete_todo(args.id)
    elif args.command == "show":
        app.show_todo_details(args.id)
    elif args.command == "search":
        results = app.search_todos(args.keyword)
        if results:
            print(f"\nFound {len(results)} todo(s) matching '{args.keyword}':")
            for todo in results:
                print(f"ID {todo['id']}: {todo['title']} [{todo['priority']}] {todo['status']}")
        else:
            print(f"No todos found matching '{args.keyword}'")
    elif args.command == "stats":
        stats = app.get_statistics()
        print("\nTodo Statistics:")
        print(f"Total todos: {stats['total']}")
        print(f"Completed: {stats['completed']}")
        print(f"Pending: {stats['pending']}")
        print(f"High priority: {stats['high_priority']}")
        print(f"Completion rate: {stats['completion_rate']}")
    else:
        # Interactive mode
        print("\n" + "="*60)
        print("TODO APPLICATION".center(60))
        print("="*60)
        print("\nAvailable commands:")
        print("  add <title>          - Add a new todo")
        print("  list                 - List all todos")
        print("  list -s <status>     - List by status (pending/completed)")
        print("  list -p <priority>   - List by priority (low/medium/high)")
        print("  update <id>         - Update a todo")
        print("  complete <id>        - Mark todo as complete")
        print("  delete <id>         - Delete a todo")
        print("  show <id>           - Show todo details")
        print("  search <keyword>     - Search todos")
        print("  stats               - Show statistics")
        print("  exit                - Exit application")
        print("="*60)

        while True:
            command = input("\nEnter command: ").strip().lower()
            if command == "exit":
                break
            elif command == "list":
                app.list_todos()
            elif command == "stats":
                stats = app.get_statistics()
                print("\nTodo Statistics:")
                print(f"Total todos: {stats['total']}")
                print(f"Completed: {stats['completed']}")
                print(f"Pending: {stats['pending']}")
                print(f"High priority: {stats['high_priority']}")
                print(f"Completion rate: {stats['completion_rate']}")
            else:
                print("Unknown command. Type 'exit' to quit.")

if __name__ == "__main__":
    main()