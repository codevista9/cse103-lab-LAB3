#!/bin/bash

echo "===== SYSTEM REPORT ====="
echo ""
echo "Current User:"
whoami

echo ""
echo "Current Date:"
date

echo ""
echo "Current Directory:"
pwd

echo ""
echo "Disk Usage:"
df -h

echo ""
echo "Memory Usage:"
free -h

echo ""
echo "System Information:"
uname -a

echo ""
echo "===== REPORT COMPLETE ====="
