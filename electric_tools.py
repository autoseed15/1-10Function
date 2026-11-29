RATE_TIER1 = 3.25
RATE_TIER2 = 4.22
RATE_TIER3 = 4.42

LIMIT_TIER1 = 150
LIMIT_TIER2 = 400

SERVICE_CHARGE = 38.22
VAT_RATE = 0.07

def is_valid_units(units):
    return units >= 0

def energy_charge(units):
    if units <= LIMIT_TIER1:
        charge = units * RATE_TIER1
    elif units <= LIMIT_TIER2:
        charge = (LIMIT_TIER1 * RATE_TIER1) + ((units - LIMIT_TIER1) * RATE_TIER2)
    else:
        charge = (
            (LIMIT_TIER1 * RATE_TIER1)
            + ((LIMIT_TIER2 - LIMIT_TIER1) * RATE_TIER2)
            + ((units - LIMIT_TIER2) * RATE_TIER3)
        )
    return round(charge, 2)

def total_bill(units):
    if not is_valid_units(units):
        return None
    subtotal = energy_charge(units) + SERVICE_CHARGE
    total = subtotal * (1 + VAT_RATE)
    return round(total, 2)

def make_record(house_no, units):
    return {
        "house": house_no,
        "units": units,
        "total": total_bill(units),
    }

def summarize(records):
    if len(records) == 0:
        return None

    count = len(records)
    total = 0
    max_bill = records[0]["total"]

    for rec in records:
        bill = rec["total"]
        total += bill
        if bill > max_bill:
            max_bill = bill

    average = round(total / count, 2)
    return {
        "count": count,
        "total": round(total, 2),
        "average": average,
        "max": round(max_bill, 2),
    }

if __name__ == "__main__":
    print("ทดลองเรียก 100 หน่วย :", total_bill(100))
    print("ทดลองเรียก 151 หน่วย :", total_bill(151))
    print("ทดลองเรียก 500 หน่วย :", total_bill(500))
