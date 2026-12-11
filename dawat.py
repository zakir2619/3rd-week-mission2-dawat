groom_guests = [
    "রহিম চাচা",
    "করিম মামা",
    "সুমি খালা",
    "জামাল ভাই",
    "রহিম চাচা",
    "নাসির স্যার"
]

bride_guests = [
    "সুমি খালা",
    "নাসির স্যার",
    "রুবি আপা",
    "তানভীর",
    "রুবি আপা"
]

friends = [
    "তানভীর",
    "সাকিব",
    "জামাল ভাই"
]

hall = ("শাপলা কমিউনিটি সেন্টার", 25)

food_price = 350

def find_duplicates(lst):
    seen = set()
    duplicates = set()

    for name in lst:
        if name in seen:
            duplicates.add(name)
        else:
            seen.add(name)

    return duplicates

def clean(lst):
    return sorted(set(lst))

def total_guests(cards, per_card=4):
    return cards * per_card

def all_guests(*lists):
    result = set()

    for lst in lists:
        result = result.union(lst)

    return result


groom_duplicates = find_duplicates(groom_guests)
bride_duplicates = find_duplicates(bride_guests)

print("বরপক্ষের Duplicate:", groom_duplicates)
print("কনেপক্ষের Duplicate:", bride_duplicates)

groom_clean = clean(groom_guests)
bride_clean = clean(bride_guests)

print("\nবরপক্ষের Clean List:", groom_clean)
print("কনেপক্ষের Clean List:", bride_clean)

groom_set = set(groom_clean)
bride_set = set(bride_clean)

all_couple_guests = groom_set.union(bride_set)

common_guests = groom_set.intersection(bride_set)

groom_only = groom_set.difference(bride_set)

bride_only = bride_set.difference(groom_set)

print("\nমোট কার্ড:", len(all_couple_guests))

print("দুই পক্ষের Common অতিথি:", sorted(common_guests))
print("শুধু বরপক্ষের:", sorted(groom_only))
print("শুধু কনেপক্ষের:", sorted(bride_only))

cards = len(all_couple_guests)

guests = total_guests(cards)

print("\nমোট কার্ড:", cards)
print("মোট অতিথি:", guests)

name, capacity = hall

print("\nহলের নাম:", name)
print("হলের Capacity:", capacity)


if guests > capacity:
    extra = guests - capacity
    print(f"{name}-এ {extra} জন বেশি হয়ে যাচ্ছে ⚠️")

elif guests < capacity:
    empty = capacity - guests
    print(f"{empty}টা সিট খালি থাকবে")

else:
    print("হলের সব সিট পূর্ণ!")

total_cost = guests * food_price

print("খাবারের মোট খরচ: ৳", f"{total_cost:,}")


everyone = all_guests(
    groom_guests,
    bride_guests,
    friends
)

print("\nতিন পক্ষ মিলিয়ে মোট কার্ড:", len(everyone))
print("সব অতিথি:", sorted(everyone))

guests_3 = total_guests(cards, 3)

print("\nপ্রতি কার্ডে ৩ জন হলে:")
print("মোট অতিথি:", guests_3)

if guests_3 > capacity:
    print(f"{guests_3 - capacity} জন বেশি")

elif guests_3 < capacity:
    print(f"{capacity - guests_3}টা সিট খালি থাকবে")

else:
    print("সব সিট পূর্ণ!")

cost_3 = guests_3 * food_price

print("খাবারের মোট খরচ: ৳", f"{cost_3:,}")
