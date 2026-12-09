import unittest
from fieldbus_tools import scale_4_20ma, motor_sync_rpm_and_slip, vfd_braking_resistor

class TestFieldbusTools(unittest.TestCase):
    def test_4_20ma(self):
        res = scale_4_20ma(12.0, 0.0, 100.0)
        self.assertEqual(res["engineering_value"], 50.0)
        self.assertEqual(res["status"], "OK")

    def test_motor(self):
        res = motor_sync_rpm_and_slip(60.0, 4, 1750.0)
        self.assertEqual(res["sync_rpm"], 1800.0)
        self.assertAlmostEqual(res["slip_percent"], 2.78, places=2)

    def test_braking(self):
        res = vfd_braking_resistor(750.0, 15.0, 0.2)
        self.assertEqual(res["r_min_ohm"], 37.5)

if __name__ == "__main__":
    unittest.main()
