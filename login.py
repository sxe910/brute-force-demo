import random
import secrets
import string
from passlib.hash import sha512_crypt


OUTPUT_FILE = "hash.txt"

def pass_gen(level: int) -> str:


	if level == 1:
		return "".join(random.choices(string.ascii_lowercase, k=4))

	elif level == 2:
		array = string.ascii_lowercase + string.digits
		return "".join(random.choices(array, k=6))

	elif level == 3:
		char_cap = random.choice(string.ascii_uppercase)
		char_low = "".join(random.choices(string.ascii_lowercase,k=7))
		digit = random.choice(string.digits)
		spec = random.choice("!@#$%")
		return char_cap + char_low + digit + spec

	elif level == 4:
		array = string.ascii_letters + string.digits + "!@#$%^&*"
		return "".join(secrets.choice(array) for _ in range(16))

	elif level == 5:
		long = []
		with open ("rockyou.txt", "r", encoding="latin-1") as f:
			for line in f:
				word = line.strip()
				if len(word) >= 12:
					long.append(word)

		return random.choice(long)
	else:
		raise ValueError("Difficulty level should be 1-5")

def hash_pass(password:str) -> str:
	return sha512_crypt.using(rounds=5000).hash(password)


def main():
	print("Password difficulty demo")
	print("1 - Very Weak (4 letters)")
	print("2 - Weak (6 characters, letters+digits)")
	print("3 - Medium (10 symbols, combination rules)")
	print("4 - Strong (16 symbols)")
	print("5 - Password from rockyou.txt")
 
	try:
		level = int(input(" Select a difficulty level (1-5): "))
	except ValueError:
		print("You need to input a number (1-5)")
		return
 
	if level not in (1, 2, 3, 4, 5):
		print(" Unavailable level. Select 1, 2, 3, 4 or 5.")
		return
 
	password = pass_gen(level)
	hash_value = hash_pass(password)
 
    
	line = f"demo_user:{hash_value}\n"
 
	with open(OUTPUT_FILE, "w") as f:
		f.write(line)
 
	print(f"\nGenerated password(for comparison): {password}")
	print(f"Hash value outputed to file: {OUTPUT_FILE}")
 
 
if __name__ == "__main__":
	main()


		
