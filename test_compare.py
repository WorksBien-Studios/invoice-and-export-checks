import json
import tempfile
import unittest
from pathlib import Path
from compare import compare, table

ROOT = Path(__file__).resolve().parent


class Checks(unittest.TestCase):
    def test_seven_snapshots(self):
        cases = json.loads((ROOT / "results.json").read_text())
        self.assertEqual(len(cases), 7)
        for name, expected in cases.items():
            with self.subTest(folder=name):
                a = ROOT / name / "expected.csv"
                b = ROOT / name / "observed.csv"
                self.assertEqual(compare(a, b), expected)
                self.assertEqual(compare(a, a), [])
                self.assertEqual(compare(b, b), [])

    def test_france_bt6_must_differ_when_present(self):
        _, rows = table(ROOT / "france/expected.csv")
        self.assertEqual(set(rows), {"absent", "same-one", "same-two",
                                    "different-one", "different-two"})
        for key, row in rows.items():
            with self.subTest(case=key):
                tax = row["BT_6"]
                same = bool(tax) and tax == row["BT_5"]
                self.assertEqual(same, key in {"same-one", "same-two"})
                self.assertEqual(row["check_currency_equality"], "yes" if same else "no")
                # Counting alone misses the two-amount, same-currency case.
                short = bool(tax) and int(row["vat_amounts"]) < 2
                self.assertEqual(row["check_amount_count"], "yes" if short else "no")
        self.assertEqual(rows["absent"]["BT_6"], "")
        self.assertEqual(rows["same-one"]["vat_amounts"], "1")
        self.assertEqual(rows["same-two"]["vat_amounts"], "2")

    def test_refresh(self):
        self.assertEqual(compare(ROOT / "shopify/expected.csv", ROOT / "shopify/refreshed.csv"),
                         [{"case_id": "020-15", "status": "unexpected"}])

    def test_order_bom_and_quotes(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d)/"a", Path(d)/"b"
            a.write_bytes(b'\xef\xbb\xbfcase_id,v\n01,"a,b"\n1,"a\nb"\n')
            b.write_bytes(b'v,case_id\n"a\nb",1\n"a,b",01\n')
            self.assertEqual(compare(a, b), [])

    def test_schema_and_empty_files(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d)/"a", Path(d)/"b"
            a.write_text("case_id,x\n1,0\n")
            b.write_text("case_id,y\n1,0\n")
            self.assertRaises(ValueError, compare, a, b)
            b.write_text("case_id,x\n")
            self.assertRaises(ValueError, compare, b, a)
            self.assertEqual(compare(a, b), [{"case_id": "1", "status": "missing"}])

    def test_invalid_rows(self):
        invalid = [b'', b'case_id\n', b'id,a\n', b'case_id,a,a\n', b'case_id, a\n',
                   b'case_id,a\n,1\n', b'case_id,a\n1,x\n1,y\n', b'case_id,x\n1,a,b\n',
                   b'case_id,x\n1,"open\n', b'case_id,x\n1,\xff', b'case_id,x\n1,\x00',
                   b'case_id,x\n1,2\n\n', b'case_id,x\n 01,a', b'case_id,x\n1,'+b'a'*1025,
                   b'x'*(4*1024*1024+1)]
        import csv
        with tempfile.TemporaryDirectory() as d:
            a = Path(d) / "input"
            for i, data in enumerate(invalid):
                with self.subTest(number=i):
                    a.write_bytes(data)
                    self.assertRaises((ValueError, csv.Error), table, a)

    def test_row_limits(self):
        with tempfile.TemporaryDirectory() as d:
            a = Path(d) / "input"
            a.write_text("case_id,x\n"+"".join(f"{i},ok\n" for i in range(10000)))
            self.assertEqual(len(table(a)[1]), 10000)
            with a.open("a") as f:
                f.write("10000,ok\n")
            self.assertRaises(ValueError, table, a)


if __name__ == "__main__":
    unittest.main()
