#!/usr/bin/env bash
cd /home/runner/work/aeon-atlas/aeon-atlas
MSG=$(cat .notify_msg.txt)
./notify "$MSG"
