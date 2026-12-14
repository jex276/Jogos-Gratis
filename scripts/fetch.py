"""Vai buscar os jogos grátis (GamerPower + Epic) e grava games.json.
Corre no GitHub Actions; só usa a biblioteca padrão do Python."""
import json, re, sys, urllib.request
from datetime import datetime, timezone

UA = {"User-Agent": "jogos-gratis/1.0 (+github pages)"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def norm(t):
    t = re.sub(r"\(.*?\)|giveaway|free|epic games|steam|gog|prime gaming", "", t.lower())
    return re.sub(r"[^a-z0-9]", "", t)


def store_of(platforms, title, text):
    p = platforms.lower()
    blob = (title + " " + text).lower()
    if "prime gaming" in blob or "amazon prime" in blob:
        return "prime"
    for key, sid in (("epic games", "epic"), ("steam", "steam"), ("gog", "gog"),
                     ("itch.io", "itch"), ("ubisoft", "ubisoft"), ("battle.net", "battlenet"),
                     ("ea app", "ea"), ("origin", "ea"), ("android", "android"),
                     ("ios", "ios"), ("vr", "vr"), ("drm-free", "drm")):
        if key in p:
            return sid
    if "stove" in blob:
        return "stove"
    return "outro"


STORE_WORDS = r"(steam|epic games|gog|indiegala|prime gaming|itch\.?io|mobile|android|ios|stove|ubisoft|pc)"


def clean_title(t):
    t = re.sub(r"\s*\(" + STORE_WORDS + r"\)", "", t, flags=re.I)
    t = re.sub(r"\s+(steam key|giveaway|key)\s*$", "", t, flags=re.I)
    return t.strip()


def iso(s):
    if not s or s == "N/A":
        return None
    try:
        return datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).isoformat()
    except ValueError:
        return None


def from_epic():
    url = ("https://store-site-backend-static.ak.epicgames.com/freeGamesPromotions"
           "?locale=pt-PT&country=PT&allowCountries=PT")
    els = get(url)["data"]["Catalog"]["searchStore"]["elements"]
    out = []
    for e in els:
        promos = e.get("promotions") or {}
        slug = e.get("productSlug") or ""
        for m in (e.get("catalogNs") or {}).get("mappings") or []:
            slug = slug or m.get("pageSlug")
        for m in e.get("offerMappings") or []:
            slug = slug or m.get("pageSlug")
        slug = (slug or "").split("/")[0]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
            slug = ""  # ex.: jogo mistério da Epic vem com "[]"
        img = None
        for k in e.get("keyImages") or []:
            if k.get("type") in ("OfferImageWide", "DieselStoreFrontWide"):
                img = k["url"]; break
        if not img and e.get("keyImages"):
            img = e["keyImages"][0]["url"]
        price = ((e.get("price") or {}).get("totalPrice") or {}).get("fmtPrice") or {}
        for status, key in (("agora", "promotionalOffers"), ("brevemente", "upcomingPromotionalOffers")):
            for group in promos.get(key) or []:
                for o in group.get("promotionalOffers") or []:
                    if (o.get("discountSetting") or {}).get("discountPercentage") != 0:
                        continue
                    out.append({
                        "id": "epic-" + e["id"],
                        "title": e["title"],
                        "store": "epic",
                        "status": status,
                        "image": img,
                        "url": f"https://store.epicgames.com/pt/p/{slug}" if slug else "https://store.epicgames.com/pt/free-games",
                        "start": o.get("startDate"),
                        "end": o.get("endDate"),
                        "worth": price.get("originalPrice"),
                        "desc": (e.get("description") or "")[:240],
                    })
    return out


def from_gamerpower():
    out = []
    for g in get("https://www.gamerpower.com/api/giveaways?type=game"):
        store = store_of(g.get("platforms", ""), g.get("title", ""), g.get("instructions", ""))
        title = clean_title(g["title"])
        out.append({
            "id": f"gp-{g['id']}",
            "title": title,
            "store": store,
            "status": "agora",
            "image": g.get("image") or g.get("thumbnail"),
            "url": g.get("open_giveaway_url") or g.get("gamerpower_url"),
            "start": iso(g.get("published_date")),
            "end": iso(g.get("end_date")),
            "worth": None if g.get("worth") in (None, "N/A") else g["worth"],
            "desc": (g.get("description") or "")[:240],
            "platforms": g.get("platforms", ""),
        })
    return out


def main():
    games, errors = [], []
    try:
        games += from_epic()
    except Exception as ex:  # noqa: BLE001
        errors.append(f"epic: {ex}")
    epic_titles = {norm(g["title"]) for g in games}
    try:
        for g in from_gamerpower():
            if g["store"] == "epic" and norm(g["title"]) in epic_titles:
                continue
            games.append(g)
    except Exception as ex:  # noqa: BLE001
        errors.append(f"gamerpower: {ex}")
    if not games:
        print("Sem dados:", errors, file=sys.stderr)
        sys.exit(1)
    data = {"updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "errors": errors, "games": games}
    with open("games.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"{len(games)} jogos; erros: {errors}")


if __name__ == "__main__":
    main()
