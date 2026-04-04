#!/usr/bin/env python3
"""
Idle Watcher — Pod self-termination on inactivity.

Monitors a workspace directory for activity. If no new file modifications
have occurred for IDLE_TIMEOUT_SECONDS (default: 1800 = 30 minutes),
terminates the pod via kubectl scale to 0 replicas.

This replaces the need for external cron jobs or TTL admission controllers.
The pod cleans up after itself.

Configuration (environment variables):
  WORKSPACE_PATH:       Directory to monitor (default: /workspace)
  IDLE_TIMEOUT_SECONDS: Inactivity timeout in seconds (default: 1800)
  POLL_INTERVAL:        Check frequency in seconds (default: 60)
  POD_NAMESPACE:        Kubernetes namespace (default: default)
  DEPLOYMENT_NAME:      Deployment to scale (default: my-deployment)

Deploy as a Kubernetes Deployment with these env vars set.
The pod terminates itself when idle timeout is reached.

Example Kubernetes manifest:
  env:
    - name: WORKSPACE_PATH
      value: "/workspace"
    - name: IDLE_TIMEOUT_SECONDS
      value: "1800"
    - name: POD_NAMESPACE
      valueFrom:
        fieldRef:
          fieldPath: metadata.namespace
    - name: DEPLOYMENT_NAME
      value: my-deployment
"""

import logging
import os
import subprocess
import time
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [idle_watcher] %(levelname)s %(message)s',
    datefmt='%Y-%m-%dT%H:%M:%S',
)
log = logging.getLogger(__name__)

WORKSPACE = Path(os.environ.get('WORKSPACE_PATH', '/workspace'))
IDLE_TIMEOUT = int(os.environ.get('IDLE_TIMEOUT_SECONDS', '1800'))
POLL_INTERVAL = int(os.environ.get('POLL_INTERVAL', '60'))
NAMESPACE = os.environ.get('POD_NAMESPACE', 'default')
DEPLOYMENT = os.environ.get('DEPLOYMENT_NAME', 'my-deployment')


def _last_activity_time() -> float:
    """
    Returns the modification time of the most recently modified file
    under the workspace directory.

    If workspace is empty or doesn't exist, returns the process start time
    (treating a fresh pod as recently active).
    """
    if not WORKSPACE.exists():
        return _start_time

    latest = 0.0
    try:
        for path in WORKSPACE.rglob('*'):
            try:
                mtime = path.stat().st_mtime
                if mtime > latest:
                    latest = mtime
            except OSError:
                # File may have been deleted between iteration and stat
                pass
    except Exception as e:
        log.error("Error scanning workspace: %s", e)
        return _start_time

    return latest if latest else _start_time


def _scale_to_zero():
    """Scale the deployment to 0 replicas, triggering pod termination."""
    log.info("Idle timeout reached. Scaling %s/%s to 0 replicas.", NAMESPACE, DEPLOYMENT)
    try:
        result = subprocess.run(
            [
                'kubectl', 'scale', 'deployment', DEPLOYMENT,
                '--replicas=0',
                f'--namespace={NAMESPACE}',
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if result.returncode == 0:
            log.info("Scale to 0 succeeded: %s", result.stdout.strip())
        else:
            log.error("Scale to 0 failed: %s", result.stderr.strip())
    except subprocess.TimeoutExpired:
        log.error("kubectl scale timed out")
    except FileNotFoundError:
        log.error("kubectl not found in PATH")
    except Exception as e:
        log.error("Error during scale: %s", e)


def _cleanup_old_workspaces(max_age_seconds: int = None):
    """Remove workspace directories older than max_age_seconds."""
    if max_age_seconds is None:
        max_age_seconds = IDLE_TIMEOUT * 2

    if not WORKSPACE.exists():
        return

    now = time.time()
    try:
        for entry in WORKSPACE.iterdir():
            if not entry.is_dir():
                continue
            try:
                age = now - entry.stat().st_mtime
                if age > max_age_seconds:
                    import shutil
                    shutil.rmtree(entry)
                    log.info("Cleaned up old workspace: %s (age: %.0fs)", entry.name, age)
            except OSError as e:
                log.debug("Error cleaning workspace %s: %s", entry.name, e)
    except Exception as e:
        log.error("Error during cleanup: %s", e)


_start_time = time.time()

log.info(
    "Idle watcher started. Workspace: %s | Timeout: %ds | Poll: %ds | Target: %s/%s",
    WORKSPACE, IDLE_TIMEOUT, POLL_INTERVAL, NAMESPACE, DEPLOYMENT,
)

if IDLE_TIMEOUT <= 0:
    log.warning("IDLE_TIMEOUT_SECONDS is 0 or negative. Disabling idle timeout.")

while True:
    time.sleep(POLL_INTERVAL)

    last_activity = _last_activity_time()
    idle_seconds = time.time() - last_activity

    log.debug("Idle for %.0fs (timeout: %ds)", idle_seconds, IDLE_TIMEOUT)

    # Clean up stale workspaces on every poll
    _cleanup_old_workspaces(max_age_seconds=IDLE_TIMEOUT * 2)

    if IDLE_TIMEOUT > 0 and idle_seconds >= IDLE_TIMEOUT:
        _scale_to_zero()
        # After scaling to 0, the pod will be terminated by Kubernetes.
        # Sleep to avoid tight loop if scale command is delayed.
        time.sleep(300)
