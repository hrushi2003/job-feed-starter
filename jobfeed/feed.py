"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        comp = j["company"].strip().lower()
        title = j["title"].strip().lower()
        city = normalize_city(j["city"])
        k = (comp,title, city)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and role text, newest first."""
    if fresher_only:
        result = fresher_feed(jobs)
    else:
        result = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

    if city:
        want = normalize_city(city)
        result = [j for j in result if j["city"] == want]

    if role_contains:
        q = role_contains.strip().lower()
        result = [j for j in result if q in j["title"].lower()]

    return sorted(result, key=lambda j: j["posted_on"], reverse=True)
