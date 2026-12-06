from jinja2 import Environment, FileSystemLoader, StrictUndefined
import os

env = Environment(loader=FileSystemLoader('templates'))
files = ['pp.html', 'medicine_reminder.html', 'medicine_info.html', 'book.html', 'home.html', 'diet_plan.html', 'family_locker.html', 'bodymap.html']

for f in files:
    try:
        src = open(os.path.join('templates', f), encoding='utf-8', errors='ignore').read()
        env.parse(src)
        print(f"✅ {f} - OK hai")
    except Exception as e:
        print(f"❌ {f} - ERROR hai: {e}")