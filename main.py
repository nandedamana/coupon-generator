#!/usr/bin/env python3
# Nandakumar Edamana
# Started 2026-02-20

import argparse
import csv
import secrets
import string

def main():
    parser = argparse.ArgumentParser(
        prog='coupon-generator',
        description='Generate personalized coupon mails from a CSV user list')

    parser.add_argument('infile')
    parser.add_argument('--email-col', type=int, required=True)
    parser.add_argument('--name-col', type=int, required=True)
    args = parser.parse_args()
    process(args.infile, args.email_col, args.name_col)

def new_token():
    # Series for queue management
    prefix = secrets.choice(['A', 'B', 'C', 'D'])
    return prefix + ''.join(secrets.choice(string.digits) for i in range(6))

def new_unique_token(used_tokens):
    while True:
        token = new_token()
        if token not in used_tokens:
            return token

def process(infile_path, email_col, name_col):
    used_tokens = []
    out = [['email', 'name', 'token']]
    with open(infile_path) as infile:
        reader = csv.reader(infile, delimiter=',')
        next(reader) # Skip the headings
        for row in reader:
            token = new_unique_token(used_tokens)
            used_tokens.append(token)
            out.append([row[email_col], row[name_col], token])

    for row in out:
        print('\t'.join(row))

if __name__ == '__main__':
    main()
