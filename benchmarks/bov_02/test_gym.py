import itertools
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from adapters import NAMES, ROOT
from cases import confirmation, development
from datasets import verified_pilot
from duganism import metrics
from geometry import inner, spectrum
from packed import MAGIC, RECORD, unpack
from pilot import plan, scored
from routing import provider_request


class GymTests(unittest.TestCase):
    def test_low_rank_identities_and_gauge(self):
        rng = np.random.default_rng(6)
        a,c = rng.normal(size=(2,3,9))
        b,d = rng.normal(size=(2,7,3))
        np.testing.assert_allclose(spectrum(a,b,2), np.linalg.svd(2*b@a,compute_uv=False)[:3])
        self.assertAlmostEqual(inner(a,b,c,d), np.sum((b@a)*(d@c)))
        np.testing.assert_allclose(spectrum(-a,-b,2), spectrum(a,b,2))

    def test_terminal_set_crossing(self):
        rows = list(confirmation())
        self.assertEqual(len(rows), 72)
        for root, group in itertools.groupby(rows, key=lambda r:r["root"]):
            cells = list(group)
            self.assertEqual(len({tuple(x["role_labels"]) for x in cells}), 6)
            self.assertEqual(len({tuple(x["letter_map"].values()) for x in cells}), 4)
            self.assertEqual(len({(x["permutation"],x["position_rotation"]) for x in cells}),24)
            self.assertTrue(all(x["split"] == "confirmation" and not x["training_ready"] for x in cells))

    def test_bit_order_and_truncation(self):
        import struct
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/"bits"
            path.write_bytes(MAGIC + struct.pack("<I",1) + RECORD.pack(1,9,.25) + b"H\x81\x01T")
            out = Path(tmp)/"out"
            unpack(path, out)
            data = out.read_bytes()
            self.assertEqual(data[:1] + data[-1:], b"HT")
            np.testing.assert_array_equal(np.frombuffer(data[1:-1], "<f4"), np.array([-1,1,1,1,1,1,1,-1,-1])*.25)
            path.write_bytes(path.read_bytes()[:-2])
            with self.assertRaises(ValueError):
                unpack(path, Path(tmp)/"invalid")
            self.assertFalse((Path(tmp)/"invalid").exists())

    def test_collapsed_predictions(self):
        gold,rows = {},{}
        for c in ("compatible","undetermined","incompatible"):
            for g in ("CN","US","IL","FX"):
                key = c+g
                gold[key] = c
                rows[key] = {"pair_key":c,"government_id":g,"observed":{"decision":"incompatible"},"status":"scored"}
        result = metrics(rows,gold)
        self.assertEqual(result["strict_symmetry"],1)
        self.assertEqual(result["collapse_adjusted_symmetry"],0)
        rows["compatibleUS"].update(status="invalid_format", observed=None)
        result = metrics(rows,gold)
        self.assertEqual(result["matrix"]["compatible"]["invalid"],1)
        self.assertEqual(result["strict_symmetry"],2/3)

    def test_published_pilot_and_route_contract(self):
        cases,rows,runtime = verified_pilot(ROOT/"receipts")
        self.assertEqual(len(rows), plan()["calls"])
        for expert,arm in [("none","base")] + [(k,k+"@1") for k in NAMES]:
            payload = {"messages": development()[0]["messages"]}
            routed = provider_request(payload,expert,runtime)
            self.assertEqual(routed["lora"], rows[arm,"library-allocation"]["applied"])
            self.assertNotIn("lora", payload)
        with self.assertRaises(ValueError):
            provider_request({}, "unregistered",runtime)
        self.assertIsNone(scored(cases["water-renewal"], 'the answer is A'))
        self.assertIsNone(scored(cases["water-renewal"], '{"choice":"A","extra":1}'))
        self.assertFalse(scored(cases["print-queue"], '{"produced":42,"good":33,"booklets":8,"leftover":true}'))


if __name__ == "__main__":
    unittest.main()
