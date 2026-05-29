import sys
import requests
import hashlib


def request_api_data(query_char):
    url = 'https://api.pwnedpasswords.com/range/' + query_char
    headers = {"User-Agent": "pwned-check-script"}
    try:
        res = requests.get(url, headers=headers, timeout=10)
    except requests.RequestException as e:
        raise RuntimeError(f'Network error: {e}')
    if res.status_code != 200:
        raise RuntimeError(f'Error fetching: {res.status_code}, check the api and try again')
    return res

def get_password_leaks_count(hashes_response, hash_to_check):
    # hashes_response: requests.Response
    # hash_to_check: string (already upper, tail part)
    lines = hashes_response.text.splitlines()
    for line in lines:
        if not line:
            continue
        parts = line.split(':')
        if len(parts) != 2:
            continue
        h, count = parts
        if h.strip().upper() == hash_to_check:
            try:
                return int(count.strip())
            except ValueError:
                return 0
    return 0

def pwned_api_check(password):
    sha1password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    first5_char, tail = sha1password[:5], sha1password[5:]
    response = request_api_data(first5_char)
    return get_password_leaks_count(response, tail)

def main(args):
    if not args:
        print("Usage: python main.py password1 password2 ...")
        return
    for password in args:
        try:
            count = pwned_api_check(password)
        except RuntimeError as e:
            print(f"Error checking password '{password}': {e}")
            continue

        if count:
            print(f"'{password}' was found {count} times... you should probably change your password!!!")
        else:
            print(f"'{password}' was NOT found. Carry on!")
    return



if __name__ == '__main__':
    main(sys.argv[1:])