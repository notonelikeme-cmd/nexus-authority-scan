import unittest

import scan


class ScanTests(unittest.TestCase):
    def test_flags_unguarded_mint(self):
        src = {"Token.sol": {"content": "function mint(address to, uint256 a) public { }"}}
        rows = scan.scan(src)
        self.assertEqual(rows[0][1], "mint")
        self.assertEqual(rows[0][2], ["NO MODIFIER: check body"])

    def test_reads_onlyowner_guard(self):
        src = {"Token.sol": {"content": "function pause() external onlyOwner { }"}}
        self.assertEqual(scan.scan(src)[0][2], ["onlyOwner"])

    def test_skips_library_files(self):
        src = {"lib/x/Lib.sol": {"content": "function mint() public { }"}}
        self.assertEqual(scan.scan(src), [])

    def test_rejects_bad_address(self):
        with self.assertRaises(ValueError):
            scan.fetch("1", "0x1234/../../evil")

    def test_rejects_bad_chain(self):
        with self.assertRaises(ValueError):
            scan.fetch("1/evil", "0x" + "a" * 40)


if __name__ == "__main__":
    unittest.main()
