import os

ENTRY = """$0 to $500 in 72h: 1-page booking sites for new dog groomers, $250 x 2, paid on delivery.
H0-3: AI assistant builds a demo groomer site: services, prices, photos, Book button to free Calendly. Host free on Netlify. Make a $250 Stripe payment link (free).
H3-6: Google Maps, "dog groomer" in 5 nearby cities. List 30 shops under 2 years old with 4.7+ stars and no Website button. Get their Instagram.
H6-8: Instagram DM all 30:
"Hi {name}, your {N} five-star Google reviews are great, but with no website, people searching 'dog groomer {city}' can't book you after hours. Sample: {demo link}. I'll build yours with your logo, prices and booking in 48h. $250, paid only after it's live. Want it?"
H8-24: Reply within 1h. On yes, get logo, prices, photos.
H24, if no yes: post the same text in a dog-grooming business Facebook group and DM groomers from Yelp's newest listings.
H24-60: Customise demo for 2 groomers, deploy on Netlify.
H60-72: Send "Live: {link}. Pay: {Stripe link}". 2 x $250 = $500.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
