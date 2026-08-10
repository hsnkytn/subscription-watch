from datetime import datetime
from demo_data import SAMPLE_RECORDS

PROJECT = 'Subscription Watch'

def main():
    print(f'\n{PROJECT}')
    print('=' * len(PROJECT))
    print('Local MVP started:', datetime.now().isoformat(timespec='seconds'))
    print('Sample records:', len(SAMPLE_RECORDS))
    for item in SAMPLE_RECORDS: print('-', item)

if __name__ == '__main__': main()
