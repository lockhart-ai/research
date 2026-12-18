"""Run the models once, check diagnostic comparisons and saved values."""
import json
from pathlib import Path
import unittest

import numpy as np

import audit


def check_tree(case, new, old, key=""):
    # Logs include platform-specific integration errors. Compare structured
    # numerical results and discrete outcomes, not the printed logs.
    if key == "logs":
        return
    if isinstance(old, dict):
        case.assertEqual(set(new), set(old))
        for child in old:
            check_tree(case, new[child], old[child], child)
    elif isinstance(old, list):
        case.assertEqual(len(new), len(old))
        for a, b in zip(new, old):
            check_tree(case, a, b, key)
    elif isinstance(old, float):
        np.testing.assert_allclose(new, old, rtol=5e-8, atol=5e-8, err_msg=key)
    else:
        case.assertEqual(new, old)


class Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = audit.run()
        cls.f = cls.out["branches"]
        cls.rel = cls.out["relay"]["320"]

    def test_saved_data(self):
        ref = json.loads(Path(__file__).with_name("results.json").read_text())
        check_tree(self, self.out, ref)

    def test_original_ladder(self):
        rows = self.out["nested"]["cases"]
        self.assertEqual([z["support"] for z in rows[:3]],
                         [[1,2,3,4,5,6], [1,3,5,6], [6]])
        audit.close([z["power"] for z in rows[:3]], 9.1)
        self.assertEqual(self.out["nested"]["mixed_permutations"], 720)
        self.assertEqual(rows[6]["support"], [3])
        self.assertEqual(rows[7]["support"], [])

    def test_fixed(self):
        v = self.out["fixed"]
        self.assertEqual([case["cases"][0]["rival"] for case in v["signals"][:3]],
                         [[1], [4], [1]])
        mixed = v["signals"][3]["cases"]
        self.assertEqual([z["separable"] for z in mixed],
                         [[], [], [], [3], [3,6], [3,6], [3,6]])
        self.assertEqual([z["rival"] for z in mixed], [[], [], [], [3], [3], [3], [3]])
        audit.close(v["separable_from_3"], [-.247372, -.339344, .967230], 1e-6)
        audit.close(v["rival_from_3"], [-.249497, -.388391, -.219177], 1e-6)
        # Independent, analytic pure lag result.
        audit.close(audit.law([0., 0., 0., .8]), [0, 0, 0, audit.B])

    def test_native_relay(self):
        audit.close([s["g"][i] for i,s in enumerate(self.rel,1)],
                    [4.756127,.603368,-.222159], 1e-6)
        for m,s in enumerate(self.rel,1):
            audit.close(s["extra_next_net"], (m+1)*s["g"][m])
            audit.close(s["W"][:m]/np.arange(1,m+1), 1/(320*s["R"]))
        v = self.out["source"]["relay"]
        audit.close(v["thresholds"], [16.581283,119.887009], 1e-6)
        self.assertTrue(all(row["max_resident_eigenvalue"]<0
                            for stage in v["scenarios"].values() for row in stage))

    def test_transfer_and_decomposition(self):
        panel = self.out["common"]
        audit.close(panel[0]["W"], audit.B)
        self.assertAlmostEqual(panel[1]["gain_3_2"], 0.)
        self.assertGreater(panel[2]["gain_3_2"], 0.)
        self.assertLess(panel[1]["native_tables"][2], panel[1]["native_tables"][1])
        self.assertGreater(panel[3]["native_tables"][2], panel[3]["native_tables"][1])
        for m in (1,2):
            w = panel[m]["W"]
            after = panel[m+1]["W"]
            capability = w[m]-w[m-1]
            changed_signal = after[m]-w[m]
            self.assertTrue(capability > 0 > changed_signal)
            self.assertGreater(capability+changed_signal, 0)
            audit.close(capability+changed_signal, after[m]-w[m-1])

    def test_freezes(self):
        ends = [self.f[k][-1] for k in ("freeze_0","freeze_1","freeze_2","live")]
        self.assertEqual([e["active"] for e in ends], [[1], [2], [3], [1,2,3]])
        for metric in ("frontier", "P"):
            self.assertTrue(np.all(np.diff([z[metric] for z in ends]) < 0))
        audit.close(ends[0]["P"], 320*audit.B-1)
        for i in (1,2):
            audit.close(self.f[f"freeze_{i}"][i-1]["x"], self.f["live"][i-1]["x"])
        audit.close(self.f["freeze_1"][1]["g"][2], -1/3)
        self.assertGreater(self.f["live"][1]["g"][2], 0)
        # There is a wide separation between settled positive populations and
        # failed probes here. This check is limited to A=320 and these forks.
        for branch in self.f.values():
            for stage in branch:
                for floor in (1e-6,.1,.5,1.,5.):
                    active = (np.flatnonzero(stage["floor_x"] >= floor)+1).tolist()
                    self.assertEqual(active, stage["active"])

    def test_bypass(self):
        one,two,_ = self.rel
        self.assertGreater(one["g"][2],two["g"][2])
        self.assertTrue(one["relative_3_2"] < 0 < two["relative_3_2"])
        for a in ("80","320"):
            first, last = self.out["bypass"][a]
            self.assertEqual(first["active"],[1,3])
            self.assertGreater(first["g"][1],0)
            self.assertGreater(first["g"][3],0)
            self.assertEqual(last["active"],[1,2] if a=="80" else [1,2,3])
        s = self.out["relay"]["80"]
        self.assertTrue(s[0]["g"][2]>0>s[1]["g"][2])


if __name__ == "__main__":
    unittest.main(verbosity=2)
