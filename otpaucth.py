import otpauth

totp = otpauth.HOTP(b"328421@pypi.org")

# generate a code for now
code: int = totp.generate(4)

# you may want to convert it to string
str_code: str = totp.string_code(code)

# verify the code
totp.verify(code,4)  # => True
totp.verify(str_code,4)  # => True

print(f"code: {code}, str_code: {str_code}")
