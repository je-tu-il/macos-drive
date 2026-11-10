import unittest
from core_engine import validate_opencore_config

class TestOpenCore(unittest.TestCase):
    def test_validation(self):
        cfg = {"Booter": {}, "Kernel": {"Quirks": {"AppleCpuPmCfgLock": True}}, "PlatformInfo": {"Generic": {"SystemProductName": "iMac20,1"}}}
        res = validate_opencore_config(cfg)
        self.assertTrue(res["is_valid"])

if __name__ == "__main__":
    unittest.main()
