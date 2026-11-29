import electric_tools

def main():
    records = []
    house_no = 1

    while True:
        raw = input(f"หน่วยไฟฟ้าของบ้านที่ {house_no} (-1 เพื่อจบ) : ")
        try:
            units = float(raw)
        except ValueError:
            print("กรุณากรอกตัวเลข")
            continue

        if units == -1:
            break

        if not electric_tools.is_valid_units(units):
            print("จำนวนหน่วยต้องไม่ติดลบ")
            continue

        if units.is_integer():
            units = int(units)

        record = electric_tools.make_record(house_no, units)
        records.append(record)
        print(f"ยอดชำระ {record['total']} บาท")
        house_no += 1

    summary = electric_tools.summarize(records)
    if summary is None:
        print("ไม่มีข้อมูล")
    else:
        print(f"จำนวนบ้าน : {summary['count']}")
        print(f"ยอดรวม : {summary['total']} บาท")
        print(f"ยอดเฉลี่ย : {summary['average']} บาท")
        print(f"ยอดสูงสุด : {summary['max']} บาท")

if __name__ == "__main__":
    main()
