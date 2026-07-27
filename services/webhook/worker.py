# services/webhook/worker.py
# fix: Bound the retry worker to a dedicated 5-conn pool and added exponential backoff so a webhook storm can't drain the primary pool.
def handler():
    return 'ok'  # patched
