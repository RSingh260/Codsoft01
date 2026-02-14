
import secrets
import string

def pw_generator(pl):
    pw= []
    
    uc= string.ascii_uppercase
    lc= string.ascii_lowercase
    d= string.digits
    syb= string.punctuation

    tchar =uc+ lc+ d+ syb

    if pl >= 4:
        pw.extend([secrets.choice(uc),secrets.choice(lc),secrets.choice(d),secrets.choice(syb)])

        pw.extend(secrets.choice(tchar) for _ in range(pl - 4))
        
    else:
        pw.extend(secrets.choice(tchar) for _ in range(pl))

    secrets.SystemRandom().shuffle(pw)

    return ''.join(pw)


try:
    pl = int(input("Enter your desired password length: "))

    if pl <= 0:
        print("Password Length must be greater than 0.")
    elif pl < 4:
        print("Warning: weak password")

    print("Generated Password:\n", pw_generator(pl))

except ValueError:
    print("Enter a valid number!")
