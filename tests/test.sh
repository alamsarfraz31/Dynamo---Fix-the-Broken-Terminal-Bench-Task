#!/bin/bash

# pytest is baked into the environment image (environment/Dockerfile).
pytest /tests/test_outputs.py -rA --ctrf=/workspace/ctrf.json

if [ $? -eq 0 ]; then
  echo 1 > /workspace/reward.txt
else
  echo 0 > /workspace/reward.txt
fi
