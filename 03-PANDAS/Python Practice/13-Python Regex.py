import re

# ==============================================================================
# PYTHON BUILT-IN: REGULAR EXPRESSIONS (`re` MODULE)
# ==============================================================================
# 1. REGEX SYMBOLS & QUANTIFIERS CHEAT SHEET
# Always use raw strings `r"..."` in Python so backslashes (`\d`, `\s`, `\w`)
# are passed directly to the regex engine instead of being treated as escapes.
#
# +-------------+--------------------------------------+-----------------------+
# | Regex Symbol| Meaning                              | Example               |
# +-------------+--------------------------------------+-----------------------+
# | \d          | Any digit from 0 to 9                | \d                    |
# | \d+         | One or more digits                   | 12345                 |
# | \d{6}       | Exactly six digits                   | 440001                |
# | \d{10}      | Exactly ten digits                   | 9876543210            |
# | [A-Z]       | Any uppercase letter                 | A, B, C               |
# | [a-z]       | Any lowercase letter                 | a, b, c               |
# | [0-9]       | Any digit                            | 0, 1, 2               |
# | [A-Z]{3}    | Exactly three uppercase letters      | ABC                   |
# | [A-Za-z]+   | One or more upper/lowercase letters  | Amit, Priya           |
# | \w          | Word char (letter, digit, underscore)| user_1                |
# | \s          | Any whitespace (space, tab, newline) | " ", \t, \n           |
# | .           | Any single character (except \n)     | a, 1, @               |
# | \.          | Literal dot (escaped with \)         | .com, .in             |
# | +           | One or more occurrences              | \d+                   |
# | *           | Zero or more occurrences             | A*                    |
# | ?           | Zero or one occurrence (optional)    | colou?r               |
# | ^           | Beginning of text                    | ^ABC                  |
# | $           | End of text                          | 123$                  |
# | (...)       | Capture group (extracted via .group) | (\d{6})               |
# +-------------+--------------------------------------+-----------------------+


print("-----------------------1------------------------")
# 2. EXTRACTING NAME & 10-DIGIT MOBILE NUMBER (`re.search`)
customers = [
    'Amit - 9876543210',
    'Priya - 9123456780',
    'Rahul - 9988776655',
    'Sneha - 8765432109'
]

# ----------------------------------------------------------
# Quest : Extract Name and Mobile Number separately from each string?
for item in customers:
    name_match = re.search(r"([A-Za-z]+)", item)
    mobile_match = re.search(r"(\d{10})", item)        # Mobile is strictly 10 digits

    name = name_match.group(1) if name_match else None
    mobile = mobile_match.group(1) if mobile_match else None
    print(f"Name: {name:<6} | Mobile: {mobile}")


print("-----------------------2------------------------")
# 3. EXTRACTING 6-DIGIT PIN CODE FROM ADDRESS
addresses = [
    'Civil Lines, Nagpur, Maharashtra 440001',
    'Andheri, Mumbai, Maharashtra 400053',
    'Kothrud, Pune, Maharashtra 411038',
    'Dharampeth, Nagpur, Maharashtra 440010'
]

# ----------------------------------------------------------
# Quest : Extract Pin Code for every address?
pincodes = [re.search(r"(\d{6})", addr).group(1) for addr in addresses]
print("Extracted Pin Codes:", pincodes)


print("-----------------------3------------------------")
# 4. EXTRACTING ALPHANUMERIC EMPLOYEE CODES
employees = [
    'Employee EMP101 belongs to IT',
    'Employee HR202 belongs to HR',
    'Employee FN303 belongs to Finance',
    'Employee EMP404 belongs to IT'
]

# ----------------------------------------------------------
# Quest : Extract Employee Code from each sentence?
for emp in employees:
    code = re.search(r"([A-Z]{2,3}\d+)", emp).group(1) # 2 or 3 A-Z & 1+ digits
    print(f"{emp}  -->  {code}")


print("-----------------------4------------------------")
# 5. EXTRACTING DOMAIN NAME FROM EMAIL (MULTIPLE CAPTURE GROUPS)
emails = [
    'aditya@gmail.com',
    'priya@yahoo.com',
    'rahul@outlook.com',
    'sneha@gmail.com'
]

# ----------------------------------------------------------
# Quest : Extract Username, Full Domain, and Domain Name using capture groups?
for email in emails:
    # Group 1: username | Group 2: domain name | Group 3: extension
    match = re.search(r"([A-Za-z0-9._-]+)@([A-Za-z]+)\.([a-z]+)", email)
    if match:
        print(f"Email: {email:<18} | Full Domain: {match.group(2)}.{match.group(3)} | Domain Only: {match.group(2)}")


print("-----------------------5------------------------")
# 6. ALL CORE PYTHON `re` FUNCTIONS (PANDAS EQUIVALENTS)
text = "Order #101 placed on 2026-05-12 and Order #202 placed on 2026-06-18"

# 1. re.search()   -> Find FIRST match anywhere in string (like str.extract / str.contains)
first_order = re.search(r"#(\d+)", text)
print("1. search()   -> First Match:", first_order.group(0), "| Group 1:", first_order.group(1))

# 2. re.match()    -> Match pattern strictly at the BEGINNING of string (like str.match)
starts_order = re.match(r"Order #\d+", text)
print("2. match()    -> Starts with 'Order #...':", bool(starts_order))

# 3. re.fullmatch()-> ENTIRE string must satisfy pattern completely (like str.fullmatch)
emp_id = "EMP101"
is_valid_id = re.fullmatch(r"[A-Z]{2,3}\d{3}", emp_id)
print("3. fullmatch()-> Is 'EMP101' exact format?:", bool(is_valid_id))

# 4. re.findall()  -> Return a list of ALL non-overlapping matches (like str.findall)
all_orders = re.findall(r"#(\d+)", text)
print("4. findall()  -> All Order Numbers:", all_orders)

# 5. re.finditer() -> Return an iterator of Match objects with start/end indices (like str.extractall)
print("5. finditer() -> Matches with positions:")
for m in re.finditer(r"#(\d+)", text):
    print(f"   Found {m.group(1)} at index {m.start()}-{m.end()}")

# 6. re.sub()      -> Regex find & replace (like str.replace)
masked_text = re.sub(r"#\d+", "#XXX", text)
print("6. sub()      -> Masked Text:", masked_text)

# 7. re.split()    -> Split string using a regex delimiter (like str.split)
messy_record = "Amit - 9876543210 | Nagpur : 440001"
parts = re.split(r"\s*[-:|]\s*", messy_record)
print("7. split()    -> Split Parts:", parts)

# 8. re.compile()  -> Pre-compile a regex pattern for faster reuse inside loops
pin_pattern = re.compile(r"\b\d{6}\b")
print("8. compile()  -> Reused pattern match:", pin_pattern.findall("Nagpur 440001, Mumbai 400053"))
```[cite: 1]

---

### Pandas `.str` vs. Python `re` Quick Mapping

| Task | Pandas `.str` Method | Python `re` Function |
|---|---|---|
| Check if pattern exists | `s.str.contains(pat)` | `bool(re.search(pat, text))` |
| Extract first match | `s.str.extract(pat)` | `re.search(pat, text).group(1)` |
| Extract all matches | `s.str.findall(pat)` | `re.findall(pat, text)` |
| Extract all with details | `s.str.extractall(pat)` | `re.finditer(pat, text)` |
| Match from start | `s.str.match(pat)` | `re.match(pat, text)` |
| Match entire string | `s.str.fullmatch(pat)` | `re.fullmatch(pat, text)` |
| Find & Replace | `s.str.replace(pat, repl)` | `re.sub(pat, repl, text)` |
| Split by pattern | `s.str.split(pat)` | `re.split(pat, text)` |
| Count occurrences | `s.str.count(pat)` | `len(re.findall(pat, text))` |