#!/usr/bin/env python3
import sys
sys.path.insert(0, ".")

from src.router.dispatcher import RouterAgent
from src.memory.memory_hub import MemoryHub

def print_help():
    help_text = """
AI Platform Terpadu 6-in-1
Modul: agent, expert, content, business, dev, research
Perintah:
  python main.py chat <pesan>    - Chat singkat
  python main.py shell           - CLI interaktif
  python main.py clear           - Reset memory
  python main.py help            - Bantuan
"""
    print(help_text)

def do_chat(msg):
    agent = RouterAgent()
    result = agent.dispatch(msg)
    m = result['module']
    o = result['output']
    print(f'[{m}] {o}')
    if result.get('disclaimer'):
        print(f"Disclaimer: {result['disclaimer']}")

def main():
    if len(sys.argv) < 2:
        print_help()
        return
    cmd = sys.argv[1]
    if cmd in ('help', '-h', '--help'):
        print_help()
    elif cmd == 'chat':
        if len(sys.argv) < 3:
            print('Usage: python main.py chat <pesan>')
            return
        do_chat(' '.join(sys.argv[2:]))
    elif cmd == 'shell':
        print('AI Assistant CLI - ketik keluar untuk keluar')
        agent = RouterAgent()
        while True:
            try:
                msg = input('Anda> ')
            except (EOFError, KeyboardInterrupt):
                break
            if msg.lower() in ('keluar', 'exit', 'quit'):
                break
            r = agent.dispatch(msg)
            print(f'[{r["module"]}] {r["output"]}')
    elif cmd == 'clear':
        MemoryHub.reset()
        print('Memory direset')
    else:
        print(f'Perintah tidak dikenal: {cmd}')

if __name__ == '__main__':
    main()
