#!/usr/bin/env python3
"""
Adversary Emulation (simple, lab-only)
- Provides a few safe emulation steps (e.g., create a file that represents persistence)
- Add modules for lateral movement, persistence, credential theft (ONLY in lab)
Usage:
  python emulate.py --action create_persistence --target /tmp/persist_test
"""
import argparse, os, sys

def create_persistence(path):
    with open(path, "w") as fh:
        fh.write("# persistence marker\n")
    print("Created marker at", path)

def cleanup_persistence(path):
    if os.path.exists(path):
        os.remove(path)
        print("Removed", path)
    else:
        print("No marker found")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--action", required=True, choices=["create_persistence","cleanup"])
    parser.add_argument("--target", default="/tmp/persist_marker")
    args = parser.parse_args()
    if args.action == "create_persistence":
        create_persistence(args.target)
    else:
        cleanup_persistence(args.target)

if __name__ == "__main__":
    main()
