"""Fasting Tracker - track intermittent fasting windows (16:8, 18:6, 20:4).
Stdlib only. Run: python3 fasting_tracker.py [--demo]
"""
import sys
from datetime import datetime, timedelta

PLANS = {"16:8": (16, 8), "18:6": (18, 6), "20:4": (20, 4)}

def status(start, hours):
    now = datetime.now()
    end = start + timedelta(hours=hours)
    elapsed = (now - start).total_seconds() / 3600
    remaining = (end - now).total_seconds() / 3600
    pct = max(0, min(100, elapsed / hours * 100))
    bar = "[" + "#" * int(pct // 5) + "-" * (20 - int(pct // 5)) + f"] {pct:.0f}%"
    print(f"\n⏱️  Fasting {hours}h — started {start.strftime('%H:%M')}, ends {end.strftime('%H:%M')}")
    print(bar)
    if remaining > 0:
        print(f"  {remaining:.1f}h left. Drink water; black tea/coffee is OK.")
    else:
        print("  ✅ Fast complete! Break it gently with something light.")

def demo():
    start = datetime.now() - timedelta(hours=10)
    status(start, 16)
    print("Demo: 16:8 fast started 10 hours ago")

def main():
    if "--demo" in sys.argv:
        demo(); return
    print("Plans: 16:8 / 18:6 / 20:4")
    plan = input("Choose plan: ").strip()
    if plan not in PLANS:
        print("Choose 16:8, 18:6 or 20:4."); return
    hours = PLANS[plan][0]
    try:
        h = int(input("Hours ago you started fasting (0 = now): "))
        start = datetime.now() - timedelta(hours=h)
        status(start, hours)
    except ValueError:
        print("Enter a whole number of hours.")

if __name__ == "__main__":
    main()
