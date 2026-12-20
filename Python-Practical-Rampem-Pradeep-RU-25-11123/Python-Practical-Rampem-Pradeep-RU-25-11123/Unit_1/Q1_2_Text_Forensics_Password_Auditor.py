# Name: Rampem Pradeep
# Roll Number: RU-25-11123

text = input("Enter a paragraph: ")
password = input("Enter password: ")
words = text.split()
sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
print("Word count:", len(words), "Sentence count:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", sum(c.isspace() for c in text))
clean = [w.strip(".,!?;:") for w in words]
print("Palindrome words:", [w for w in clean if len(w)>1 and w.lower()==w.lower()[::-1]])
print("Reversed words:", [w[::-1] for w in words])
email = next((w.strip(".,!?") for w in words if "@" in w), "")
if email:
    left, sep, right = email.partition("@")
    print("Masked email:", left[:1] + "*"*(len(left)-1) + sep + right)
rules = [len(password)>=10,
         any(c.isupper() for c in password) and any(c.islower() for c in password),
         any(c.isdigit() for c in password),
         any(not c.isalnum() and not c.isspace() for c in password),
         not any(c.isspace() for c in password)]
labels = ["Length >= 10", "Mixed case", "Digit", "Symbol", "No spaces"]
for label, ok in zip(labels, rules): print(label, "Pass" if ok else "Fail")
print("Password strength:", sum(rules), "/ 5")
