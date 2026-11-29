import electric_tools

def run_tests():
    # กรณี 0 หน่วย
    assert electric_tools.energy_charge(0) == 0.0
    assert electric_tools.total_bill(0) == 40.9

    # กรณีค่าติดลบ
    assert electric_tools.is_valid_units(-5) is False
    assert electric_tools.total_bill(-5) is None

    # ค่าขอบขั้นที่ 1 (150 กับ 151)
    assert electric_tools.energy_charge(150) == 487.5
    assert electric_tools.total_bill(150) == 562.52
    assert electric_tools.energy_charge(151) == 491.72
    assert electric_tools.total_bill(151) == 567.04

    # ค่าขอบขั้นที่ 2 (400 กับ 401)
    assert electric_tools.energy_charge(400) == 1542.5
    assert electric_tools.total_bill(400) == 1691.37
    assert electric_tools.energy_charge(401) == 1546.92
    assert electric_tools.total_bill(401) == 1696.1

    # ค่าทั่วไปตามตารางตรวจคำตอบ
    assert electric_tools.total_bill(100) == 388.65
    assert electric_tools.total_bill(500) == 2164.31

    # ทดสอบ summarize กรณี list ว่าง และกรณีมีข้อมูล 3 หลัง
    assert electric_tools.summarize([]) is None

    records = [
        electric_tools.make_record(1, 100),
        electric_tools.make_record(2, 151),
        electric_tools.make_record(3, 500),
    ]
    assert electric_tools.summarize(records) == {
        "count": 3,
        "total": 3120.0,
        "average": 1040.0,
        "max": 2164.31,
    }

    print("ผ่านการทดสอบทั้งหมด")

if __name__ == "__main__":
    run_tests()
