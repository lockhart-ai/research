"""Run with python3 -B test_trace.py. Optional --full refreshes every numeric result in memory."""
import argparse
import csv
import json
from pathlib import Path
import unittest
import study
import sweep
from trace import run, measure, one, B, moments, public_bounds, bits, np
from independent import audit
from source import priced_relay as original
DIR=Path(__file__).resolve().parent
data=json.loads((DIR/"results.json").read_text())
with (DIR/"sweep.csv").open(newline="") as f:
    grid=list(csv.DictReader(f))
source=json.loads((DIR/"source"/"benchmark_04.json").read_text())


def match(left,right,tol=3e-7,key=""):
    if isinstance(right,dict):
        assert set(left)==set(right),key
        for field in right:
            match(left[field],right[field],tol,key+"/"+field)
    elif isinstance(right,(list,tuple)):
        if len(left)!=len(right):
            raise AssertionError(key)
        if not right:
            return
        if isinstance(right[0],(int,float)):
            np.testing.assert_allclose(left,right,atol=tol,rtol=tol,err_msg=key)
            return
        for i,(x,y) in enumerate(zip(left,right)):
            match(x,y,tol,key+f"/{i}")
    elif isinstance(right,(float,int)):
        if abs(left-right)>tol*(1+abs(right)):
            raise AssertionError((key,left,right))
    elif left!=right:
        raise AssertionError((key,left,right))

def check_grid(rows,expected):
    assert len(rows)==len(expected)
    for out,ref in zip(rows,expected):
        for k,v in out.items():
            if v=="":
                assert ref[k]==""
            else:
                match(v,float(ref[k]),key=f'{out["A"]} {out["retention"]} {k}')


class Evidence(unittest.TestCase):
    def test_input_and_old_benchmark(self):
        study.checks()
        for tag,(A,s) in study.CASES.items():
            old=source["relay"][str(A)]
            replay=data[tag]["single"]["relay"]
            for i,row in enumerate(old):
                for field in ("W","g","R"):
                    match(replay[i][field],row[field],1e-7)
                match(replay[i]["gross"],row["P"],1e-7)
                match(original.relay(np.array(row["x"])),row["W"][:i+2],1e-10)
        for i,row in enumerate(source["branches"]["live"]):
            match(data["reference"]["single"]["relay"][i]["x"],row["x"])

    def test_exact_rational_joint_cells(self):
        cases=[(1.40661704,.5,2,1),(1.45413283,.5,3,1),
               (6.47217614,.89,2,1),(6.47217614,.89,3,1),
               (7.20210047,.89,2,1),(7.20210047,.89,3,1),
               (7.36836,.89,1,8),(7.36836,.89,3,8),
               (1.526922,.5,1,8),(8.15730846,.89,2,8)]
        for n,s,k,j in cases:
            val,cells=measure(n,s,(j,),depth=k,details=True)
            info,pairs=audit(n,s,k,j)
            p,d=cells[-1][0]
            np.testing.assert_allclose(np.stack([p-d,p+d],axis=2)*.5,
                                       np.array(pairs,float),atol=2e-13,rtol=0)
            self.assertLess(abs(info-val[-1,0]),2e-13)
        def exact_three(n):
            return [audit(n,.89,k,1)[0] for k in (1,2,3)]
        first,second=exact_three(6.47217614),exact_three(7.20210047)
        self.assertAlmostEqual((2.1*first[2]/first[1]-3.1)/3,-.01288079,places=7)
        self.assertAlmostEqual((5000*second[2]/8.20210047-3.1)/3,.03822163,places=7)

    def test_field_and_contact_limits(self):
        for n in (0,.7,7.2,100):
            for s in (0,.2,.5,.89,.99):
                W=measure(n,s,study.MENU,details=True)[0]
                w=public_bounds(n,s)
                self.assertGreaterEqual(np.min(np.diff(W,axis=0)),-1e-12)
                self.assertGreaterEqual(np.min(np.diff(W,axis=1)),-1e-12)
                self.assertLessEqual(W.max(),w[1]+2e-11)
                self.assertLessEqual(w[1],B+2e-11)
                self.assertAlmostEqual(one(n,s),W[0,1],places=12)
                if s==0:
                    np.testing.assert_allclose(W,bits(.8*(1-n)/(1+n)),atol=1e-12)
                if n==0:
                    np.testing.assert_allclose(W,B,atol=1e-12)
                if n>0:
                    self.assertLessEqual(study.resolution(n,s)["guaranteed"],w[1]+2e-11)

    def test_donor_preserves_current_information(self):
        for n,s in [(1.406617,.5),(7.2021,.89)]:
            q=.8/(1+n)
            M,L=moments(q,-q*n,s,4)
            D=measure(n,s,study.MENU,mode="donor")
            np.testing.assert_allclose(D,np.repeat(D[:1],4,axis=0),atol=1e-12)
            self.assertAlmostEqual(D[0,0],bits(q),places=12)
            self.assertAlmostEqual(D[0,1],.5*(bits(q-q*n*M[2])+bits(q+q*n*M[2])),places=12)
            self.assertGreater(D[0,1],D[0,0])
        for tag in study.CASES:
            c=data[tag]["common"]["1"]
            self.assertGreater(c["donor_g"][1][1],0)
            self.assertGreater(c["donor_g"][0][1],c["donor_g"][1][1])

    def test_mass_power_and_tails(self):
        for tag,(A,s) in study.CASES.items():
            for v in data[tag]["common"].values():
                self.assertAlmostEqual(v["stock_before_release"]-v["after_release"],v["N"])
                self.assertAlmostEqual(sum(v["mass_by_age_1_to_4"])+v["N"]*s**4,v["outflow"])
            paths=list(data[tag]["single"].values())
            for obj in data[tag]["price"].values():
                paths.extend(obj.values())
            for path in paths:
                for r in path:
                    x,g=np.array(r["x"]),np.array(r["g"])
                    depth=np.repeat(np.arange(1,5),len(x)//4)
                    match(A*r["R"]*(x@r["W"]),r["gross"],1e-11)
                    match(r["gross"]-r["ops"]-r["slots"],depth@(x*g),2e-10)
                    self.assertAlmostEqual(sum(x),r["N"])
                    self.assertLessEqual(r["gross"],A*r["R"]*B*r["N"]+1e-8)
                    self.assertEqual(len(np.flatnonzero(np.array(r["min_x"])>=.5)),len(r["sustained"]))
            for name in ("live","donor","freeze1","relay","pristine"):
                z=data[tag]["single"][name][-1]
                self.assertLess(abs(z["resource_slack"]),2e-7)
                match(z["ops"]+z["slots"],z["gross"],2e-7)

    def test_different_integrator(self):
        for tag,(A,s) in study.CASES.items():
            for name,params in [("live",{}),("donor",{"mode":"donor"}),("freeze1",{"cut":1})]:
                alt=run(A,s,method="BDF",sample=False,**params)
                for row,base in zip(alt,data[tag]["single"][name]):
                    for key in ("x","R","W","g","min_x","max_x"):
                        match(row[key],base[key],2e-6)

    def test_reversal_and_alternatives(self):
        for tag in study.CASES:
            obj=data[tag]
            series=obj["single"]
            self.assertGreater(series["live"][0]["g"][1],0)
            self.assertLess(series["follow"][0]["g"][1],0)
            self.assertLess(series["freeze1"][1]["g"][2],0)
            self.assertEqual(series["donor"][-1]["sustained"],[[1,1]])
            self.assertEqual(obj["price"]["0.05"]["live"][-1]["sustained"],[[1,8]])
            self.assertLess(max(obj["price"]["0.05"]["live"][-1]["g"][9:]),0)
            self.assertGreater(obj["common"]["4"]["max_sensor_bill_lower"],1.)
            if tag=="reference":
                self.assertLess(series["live"][1]["g"][2],0)
                self.assertEqual(series["live"][-1]["sustained"],[[2,1]])
            else:
                self.assertGreater(series["live"][1]["g"][2],0)
                self.assertEqual(series["live"][-1]["sustained"],[[3,1]])
                self.assertEqual(series["bypass"][1]["sustained"],[[3,1]])
                self.assertEqual(obj["price"]["0.5"]["live"][-1]["sustained"],[[3,0]])
                self.assertLess(max(obj["price"]["0.5"]["freeze1"][1]["g"][18:27]),0)

    def test_sweep_and_edges(self):
        for A,target in zip([20,80,320,5000],[(0,0,0,0),(0,0,0,0),(27,21,0,0),(27,12,5,1)]):
            rows=[r for r in grid if int(r["A"])==A]
            self.assertEqual(len(rows),100)
            self.assertEqual((sum(float(r["g2"])>0 for r in rows),
                              sum(float(r["min2"])>=.5 for r in rows),
                              sum(int(r["sequence"]) for r in rows),
                              sum(int(r["new_advantage"]) for r in rows)),target)
        picks=[250,385,389,390]
        check_grid([sweep.evaluate((int(grid[i]["A"]),i%100)) for i in picks],
                   [grid[i] for i in picks])
        hit=[float(s) for s,v in data["scan_hit"]["edge"].items()
             if v["freeze_g3"]<0<v["g3"] and [3,1] in v["stages"][-1]["sustained"]]
        self.assertEqual(hit,[i/1000 for i in range(883,893)])
        self.assertAlmostEqual(study.threshold(),.3514443873,places=8)

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("use normal python without -O")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--workers",type=int,default=1)
    args=parser.parse_args()
    done=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Evidence))
    if not done.wasSuccessful():
        raise SystemExit(1)
    if args.full:
        match(json.loads(json.dumps(study.study(args.workers),default=study.encode,allow_nan=False)),data)
        check_grid(sweep.collect(args.workers),grid)
        print("All archived outputs independently replayed in memory.")
