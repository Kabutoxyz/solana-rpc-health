#!/usr/bin/env python3
"""Solana RPC Health Checker."""
import requests, time, json

ENDPOINTS = [
    'https://api.mainnet-beta.solana.com',
    'https://solana-api.projectserum.com',
]

def check_rpc(url):
    start = time.time()
    try:
        r = requests.post(url, json={"jsonrpc":"2.0","id":1,"method":"getSlot"}, timeout=10)
        latency = (time.time() - start) * 1000
        slot = r.json().get('result', 0)
        return {'url': url, 'slot': slot, 'latency_ms': round(latency, 1), 'status': 'ok'}
    except Exception as e:
        return {'url': url, 'status': 'error', 'error': str(e)}

if __name__ == '__main__':
    for ep in ENDPOINTS:
        result = check_rpc(ep)
        print(json.dumps(result, indent=2))
