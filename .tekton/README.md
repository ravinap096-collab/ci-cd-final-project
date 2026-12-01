# CI/CD Tools and Practices Final Project Tekton Workflows

This directory will contain all the Tekton workflows you create in the CI/CD Tools and Practices Final Project.
apiVersion: tekton.dev/v1beta1
kind: Task
metadata:
  name: cleanup
spec:
  steps:
    - name: remove
      image: registry.access.redhat.com/ubi8/ubi-minimal:latest
      script: |
        #!/bin/sh
        echo "Cleaning up workspace..."
        rm -rf /workspace/source/*
        echo "Cleanup completed."
---
apiVersion: tekton.dev/v1beta1
kind: Task
metadata:
  name: nose
spec:
  params:
    - name: args
      type: string
      default: "-v"
  steps:
    - name: nosetests
      image: python:3.9-slim
      script: |
        #!/bin/sh
        set -e
        pip install --no-cache-dir -r requirements.txt nose
        nosetests $(params.args)
