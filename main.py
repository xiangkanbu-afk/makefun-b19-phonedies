import os

JOKE = "At 1% my phone let me type 'Mom, I love yo' and died — so my last words are a typo, and now she thinks I was kidnapped by autocorrect."

def main():
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars, must be 1-140"
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
