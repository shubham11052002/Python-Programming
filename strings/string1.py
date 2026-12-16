name = "My name is shubham sharma"

print(name[0:9])   #start from 0 and go from given length-1
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print("strip ",name.strip())
print("replace ",name.replace("python", "javascript"))
print(name.split())
print("-".join(["hello", "python"]))
print(name.find("python"))
print(name.count("o"))
print(name.startswith("hello"))
print(name.endswith("programming"))
print("123".isdigit())
print("Hello".isalpha())
print("Hello123".isalnum());
print(name.index("is"));
print("N" in name, " exists in name")