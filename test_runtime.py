import csv, io, pathlib, subprocess, tempfile, unittest
ROOT=pathlib.Path(__file__).parent
class RuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(); cls.binary=pathlib.Path(cls.tmp.name)/'runtime'
        subprocess.run(['cc','-std=c11','-O2','-Wall','-Wextra','-Werror',str(ROOT/'runtime.c'),'-o',str(cls.binary)],check=True)
        cls.text=subprocess.check_output([str(cls.binary)],text=True);cls.rows=list(csv.DictReader(io.StringIO(cls.text)))
    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()
    def test_sizes(self):self.assertEqual([int(r['n']) for r in self.rows],[100,200,300,400,500])
    def test_operations(self):
        for r in self.rows:self.assertEqual(int(r['operations']),100*int(r['n'])**2)
    def test_nonnegative(self):self.assertTrue(all(float(r['cpu_seconds'])>=0 for r in self.rows))
    def test_quadratic_ratio(self):self.assertEqual(int(self.rows[-1]['operations'])/int(self.rows[0]['operations']),25)

class RepeatedBenchmarkTests(unittest.TestCase):
    def test_invalid_repeat_count(self):
        from benchmark_repeated import benchmark
        with self.assertRaises(ValueError): benchmark(1)
    def test_summary(self):
        from benchmark_repeated import benchmark
        rows=benchmark(3)
        self.assertEqual(len(rows),5)
        for row in rows:
            self.assertEqual(row["repeats"],3)
            self.assertEqual(row["operations"],100*row["n"]**2)
            self.assertLessEqual(row["min_cpu_seconds"],row["median_cpu_seconds"])
            self.assertLessEqual(row["median_cpu_seconds"],row["max_cpu_seconds"])

if __name__=='__main__':unittest.main(verbosity=2)
