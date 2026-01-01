import random 
word=int(input("Enter the length of the password: "))
print("Select Mode")
mode=int(input("Enter '1' for Normal mode and '2' for Memorable mode: "))
if mode==1:
    ch1=input("Do you want lowercase letters(y/n)?: ").lower().strip()
    ch2=input("Do you want uppercase letters(y/n)?: ").lower().strip()
    ch3=input("Do you want numerical values in your password(y/n)?: ").lower().strip()
    ch4=input("Do you want special characters in your password(y/n)?: ").lower().strip()
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    numbers = "0123456789"
    symbols = "!@#$%^&*()_+[]{}|;:,.<>?/"
    pas=""
    if ch1=='y':
        pas+=lowercase
    if ch2=='y':
        pas+=uppercase
    if ch3=='y':
        pas+=numbers
    if ch3=='y':
        pas+=symbols
    if not pas:
        print("Error: You must select at least one character type!")
        exit()
    password_chars = []
    if ch1 == 'y':
        password_chars.append(random.choice(lowercase))
    if ch2 == 'y':
        password_chars.append(random.choice(uppercase))
    if ch3 == 'y':
        password_chars.append(random.choice(numbers))
    if ch4 == 'y':
        password_chars.append(random.choice(symbols))
    remaining_length = word - len(password_chars)
    for _ in range(remaining_length):
        password_chars.append(random.choice(pas))
    random.shuffle(password_chars)
    password = ''.join(password_chars)
    print("Generated password:", password)

    strength_score = 0
    if word >= 12:
        strength_score += 2
    elif word >= 8:
        strength_score += 1
    types_count = sum([ch1 == 'y', ch2 == 'y', ch3 == 'y', ch4 == 'y'])
    if types_count >= 3:
        strength_score += 2
    elif types_count == 2:
        strength_score += 1
    if strength_score >= 4:
        strength = "Strong"
    elif strength_score >= 2:
         strength = "Medium"
    else:
         strength = "Weak"
    print("Password strength:", strength)
elif mode==2:
    words=["Bake","cake","fish","eagle","blue","ocean","cardboard","minimal","lock","easy","window","pigeon","camel"]
    choi=int(input("Select the number of words you want in your password(NOT MORE THAN 4): "))
    if choi > 4 or choi < 1:
        print("Invalid choice. Please select between 1 and 4.")
    else: 
        selected_words = random.sample(words, choi)
        for i in range(len(selected_words)):
            if random.choice([True, False]):
                selected_words[i] = selected_words[i].capitalize()
        separators = ["_", "-", ".", ""]
        separator = random.choice(separators)
        password = separator.join(selected_words)
        number = str(random.randint(10, 99))
        password += number
        special_chars = "!@#$%"
        password += random.choice(special_chars)
        if len(password) < word:
            remaining = word - len(password)
            filler_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%"
            for _ in range(remaining):
                password += random.choice(filler_chars)

        print("Generated memorable password:", password)
    

        print("Generated memorable password:", password)
    
        score = 0
        if choi == 1:
            score += 1
        elif choi == 2:
            score += 2
        else:  
            score += 3
        if any(c.isupper() for c in password):
            score += 1

        if any(c.isdigit() for c in password):
            score += 1
        if any(c in "!@#$%" for c in password):
            score += 1
        if len(password) >= 16:
            score += 2
        elif len(password) >= 12:
            score += 1
        if score <= 3:
            strength = "Weak"
        elif score <= 6:
            strength = "Medium"
        else:
            strength = "Strong"
        extra_chars = sum(c.isdigit() or c in "!@#$%" for c in password)
        if choi >= 2 and extra_chars <= 2:
            memorability = "Easy"
        elif choi == 1 or extra_chars > 2:
            memorability = "Hard"
        else:
            memorability = "Medium"
        print("Password Strength:", strength)
        print("Memorability:", memorability)
else:
    print("You can only enter 1 or 2")


