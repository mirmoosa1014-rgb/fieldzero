import json,math,unittest,threading,urllib.request,urllib.error
from pathlib import Path
from fieldzero.core import *
from fieldzero.server import create_server
class Science(unittest.TestCase):
    def test_linear_solver(self):self.assertEqual(solve([[2,0],[0,4]],[6,8]),[3,2])
    def test_singular(self):
        with self.assertRaises(ValueError):solve([[0]],[1])
    def test_seed_determinism(self):self.assertEqual(scenario(300),scenario(300))
    def test_invalid_seed(self):
        for seed in [True,-1,1.5,100001]:
            with self.assertRaises(ValueError):scenario(seed)
    def test_calibration_reference_hidden(self):self.assertTrue(all(r['reference'] is None for r in scenario(300)))
    def test_fit_iterator(self):self.assertEqual(fit(iter([100,101])),fit([100,101]))
    def test_empty_fit(self):
        with self.assertRaises(ValueError):fit([])
    def test_coefficients(self):
        c=fit(range(100,112))['coefficients']
        for actual,expected in zip(c,[2,4,2]):self.assertAlmostEqual(actual,expected,delta=.12)
    def test_noise_rejection(self):
        for value in [True,float('nan'),float('inf')]:
            with self.assertRaises(ValueError):corrected(value,20,fit([100]),'raw')
    def test_metrics_oracle(self):
        rows=[dict(truth=39,observed=41,temperature=20),dict(truth=41,observed=39,temperature=20)]
        m=evaluate(rows,fit([100]),'raw');self.assertEqual(m['rmse'],2);self.assertEqual(m['bias'],0);self.assertEqual(m['false_positive'],1);self.assertEqual(m['false_negative'],1)
    def test_heldout_improvement_and_failure(self):
        model=fit(range(100,112))
        self.assertLess(evaluate(scenario(300),model,'learned')['rmse'],evaluate(scenario(300),model,'offset')['rmse'])
        self.assertGreater(evaluate(scenario(300,'reversed'),model,'learned')['rmse'],evaluate(scenario(300,'reversed'),model,'raw')['rmse'])
    def test_saved_splits(self):
        b=json.loads(Path('results/benchmark.json').read_text())
        self.assertFalse(set(b['train_seeds'])&set(b['test_seeds']));self.assertFalse(set(b['validation_seeds'])&set(b['test_seeds']))
        self.assertEqual(len(b['metrics']),240);self.assertEqual(b['selected'],min(b['candidates'],key=lambda c:c['validation_rmse']))
class Server(unittest.TestCase):
    def test_routes(self):
        server=create_server(0);thread=threading.Thread(target=server.serve_forever);thread.start();base=f'http://127.0.0.1:{server.server_port}'
        try:
            with urllib.request.urlopen(base+'/replays.json') as response:self.assertEqual(set(json.load(response)),set(FAMILIES))
            with self.assertRaises(urllib.error.HTTPError) as cm:urllib.request.urlopen(base+'/../fieldzero/core.py')
            self.assertEqual(cm.exception.code,404);cm.exception.close()
        finally:server.shutdown();server.server_close();thread.join()
