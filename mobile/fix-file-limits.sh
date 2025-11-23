#!/bin/bash
# Fix "too many open files" error on macOS
# This increases the file descriptor limit for the current session

echo "Fixing file descriptor limits..."

# Check current limits
echo "Current limits:"
ulimit -n

# Increase the limit (this is temporary for the current session)
ulimit -n 10240

echo "New limit:"
ulimit -n

echo ""
echo "To make this permanent, add this to your ~/.zshrc or ~/.bash_profile:"
echo "ulimit -n 10240"
echo ""
echo "Or run this command before starting Expo:"
echo "ulimit -n 10240 && npm start"

