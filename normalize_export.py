"""Normalize a complete local Graph GDAP export. Created by Dewald."""
import argparse
import json
import sys
from analyzer import read_input, analyze, InputError

def normalize(data):
    if not isinstance(data,dict) or data.get('@odata.nextLink') or not isinstance(data.get('value'),list):
        raise InputError('Supply a complete merged Graph value array without a nextLink.')
    result={'schema_version':1,'records':[]}
    for item in data['value']:
        if not isinstance(item,dict):
            raise InputError('Invalid relationship record.')
        result['records'].append({'status':item.get('status'),'endDateTime':item.get('endDateTime'),
            'autoExtendDuration':item.get('autoExtendDuration','unknown'),'privileged_roles':None})
    analyze(result)
    return result

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input')
    args=cli.parse_args()
    try:
        print(json.dumps(normalize(read_input(args.input)),indent=2))
        return 0
    except (OSError,ValueError,TypeError,RecursionError):
        print('Export invalid or incomplete. Check schema, pagination and size.',file=sys.stderr)
        return 2
if __name__=='__main__':
    sys.exit(main())
