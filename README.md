# pass 🔐

A simple Python script that checks whether your passwords have been exposed in known data breaches using the Have I Been Pwned API.

This project uses the k-Anonymity model, meaning your full password is never sent over the internet.

---

## Features

* Check multiple passwords from the command line
* Uses SHA-1 hashing
* Secure k-Anonymity API implementation
* Handles network/API errors gracefully
* Lightweight and beginner-friendly

---

## Technologies Used

* Python 3
* requests
* hashlib
* Have I Been Pwned API

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Mria-mz/pass.git
cd pass
```

Install dependencies:

```bash
pip install requests
```

---

## Usage

Run the script from the terminal and pass passwords as arguments:

```bash
python main.py password123 mypassword 
```

Example output:

```bash
'password123' was found 12039482 times... you should probably change your password!!!
'mypassword' was NOT found. Carry on!
```

---

## How It Works

1. The password is hashed using SHA-1
2. Only the first 5 characters of the hash are sent to the API
3. The API returns matching hash suffixes
4. The script checks whether the password hash exists in the response

This approach protects user privacy by never sending the complete password hash.

---

## Project Structure

```bash
.
├── main.py
└── README.md
```

---

## API Reference

This project uses the Have I Been Pwned Passwords API:

[https://haveibeenpwned.com/API/v3#PwnedPasswords](https://haveibeenpwned.com/API/v3#PwnedPasswords)



---



## Author

Made with 🖤 by Maria Mz
