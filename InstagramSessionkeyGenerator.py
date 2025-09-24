import random
import string
import re

# Extract user ID from Instagram link
def extract_user_id(insta_link):
    match = re.search(r"instagram\.com/([^/?#]+)/?", insta_link)
    if match:
        return match.group(1)
    return None

# Generate a realistic Instagram-style cookie
def generate_realistic_cookie(user_id):
    # sessionid: 32 characters, letters+digits
    sessionid = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    
    # shbid and shbts: random numbers
    shbid = ''.join(random.choices(string.digits, k=5))
    shbts = f"{''.join(random.choices(string.digits, k=10))}.{''.join(random.choices(string.digits, k=7))}"
    
    # datr: random letters+digits + underscore + letters+digits
    datr = f"{''.join(random.choices(string.ascii_letters + string.digits, k=12))}_{''.join(random.choices(string.ascii_letters + string.digits, k=11))}"
    
    # ds_user_id: the user ID
    ds_user_id = user_id
    
    # Build full cookie string
    cookie = f"sessionid={sessionid}; shbid={shbid}; shbts={shbts}; datr={datr}; ds_user_id={ds_user_id}"
    
    return cookie

# ---------------- Main Program ----------------

print("=== Realistic Simulated Instagram Session Cookie ===\n")

# Ask Instagram profile link
link_input = input("Enter Instagram profile link: ").strip()
user_id = extract_user_id(link_input)

if not user_id:
    print("❌ Invalid Instagram link.")
else:
    cookie = generate_realistic_cookie(user_id)
    print("\n✅ Simulated Session Cookie for:", user_id)
    print("Instagram Link:", f"https://www.instagram.com/{user_id}/")
    print("Session Cookie:", cookie)
