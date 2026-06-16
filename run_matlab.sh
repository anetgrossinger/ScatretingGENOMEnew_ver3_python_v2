#!/bin/bash

# MATLAB Runner Script
# Usage: ./run_matlab.sh <path> <function_name> <parameters...>
# Example: ./run_matlab.sh justSphereCode saveData 100 'PW' 1 12 20 633 1.5 5e-8

# Check if we have at least 3 arguments (path, function name, and at least one parameter)
if [ $# -lt 3 ]; then
    echo "Usage: $0 <path> <function_name> <parameters...>"
    echo "Example: $0 justSphereCode saveData 100 'PW' 1 12 20 633 1.5 5e-8"
    exit 1
fi

# Get the path and function name
MATLAB_PATH="$1"
FUNCTION_NAME="$2"

# Shift to get remaining parameters
shift 2
PARAMS="$@"

# Construct the MATLAB command
MATLAB_CMD="cd('/Users/tamirgrossinger/code/ScatretingGENOMEnew/$MATLAB_PATH'); $FUNCTION_NAME($PARAMS); exit"

echo "Running MATLAB with command:"
echo "Path: $MATLAB_PATH"
echo "Function: $FUNCTION_NAME"
echo "Parameters: $PARAMS"
echo "Full command: $MATLAB_CMD"
echo "----------------------------------------"

# Run MATLAB
matlab -nodesktop -nosplash -r "$MATLAB_CMD"
