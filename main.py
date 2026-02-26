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
    parser.add_argument('--remarks-col', type=int)
    args = parser.parse_args()
    process(args.infile, args.email_col, args.name_col, args.remarks_col)

def new_token():
    # Series for queue management
    pfx1 = secrets.choice(['A', 'B', 'C', 'D'])
    # One more alphabet for more choices with less characters
    # (compared to digits). Using less-confusing alphabets.
    pfx2 = secrets.choice(['Q', 'W', 'R', 'T', 'Y', 'U', 'P', 'J', 'K', 'H', 'X', 'M'])
    sfx  = ''.join(secrets.choice(string.digits) for i in range(3))
    return f'{pfx1}{pfx2}-{sfx}'

def new_unique_token(used_tokens):
    while True:
        token = new_token()
        if token not in used_tokens:
            return token

def process(infile_path, email_col, name_col, remarks_col):
    used_tokens = []

    headings = ['email', 'name', 'token']
    if remarks_col != None:
        headings.append('remarks')

    out = [headings]
    with open(infile_path) as infile:
        reader = csv.reader(infile, delimiter=',')
        next(reader) # Skip the headings
        for row in reader:
            token = new_unique_token(used_tokens)
            used_tokens.append(token)

            outrow = [row[email_col], row[name_col], token]
            if remarks_col != None:
                outrow.append(row[remarks_col])

            out.append(outrow)

    for row in out:
        print('\t'.join(row))

if __name__ == '__main__':
    main()
