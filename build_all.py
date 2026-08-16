#!/usr/bin/env python3
"""Rebuild every generated file. Run after editing index.html's header or
footer, _content/articles.py, or the GROUPS list in build_faq.py."""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
for script in ("build_shared.py", "build_products.py", "build_process.py", "build_contact.py", "build_blog.py", "build_faq.py"):
    print("\n=== %s ===" % script)
    if subprocess.call([sys.executable, os.path.join(HERE, script)]) != 0:
        sys.exit("failed: " + script)
print("\nAll pages rebuilt.")
