import copy,json,unittest
from pathlib import Path
from fieldzero.core import corrected,validate_model

class CalibrationValidation(unittest.TestCase):
    def setUp(self):self.model=json.loads(Path('results/model.json').read_text())
    def test_rejects_truncated_and_extra_coefficients(self):
        for coefficients in [[],self.model['coefficients'][:-1],self.model['coefficients']+[1]]:
            model=copy.deepcopy(self.model);model['coefficients']=coefficients
            with self.assertRaises(ValueError):corrected(30,25,model,'learned')
    def test_rejects_invalid_schema_degree_and_numbers(self):
        for key,value in [('schema',True),('schema',2),('degree',True),('degree',2.0),('offset',float('nan')),('offset',None),('coefficients',[1,2,float('inf')]),('coefficients',[1,True,3])]:
            model=copy.deepcopy(self.model);model[key]=value
            with self.assertRaises(ValueError):corrected(30,25,model,'learned')
    def test_valid_model_preserves_polynomial(self):
        self.assertIs(validate_model(self.model),self.model)
        for temperature in [10,20,30,42]:
            x=(temperature-20)/10
            expected=30-sum(c*x**i for i,c in enumerate(self.model['coefficients']))
            self.assertAlmostEqual(corrected(30,temperature,self.model,'learned'),expected)
    def test_raw_reading_does_not_require_calibration(self):
        self.assertEqual(corrected(30,20,None,'raw'),30)
