"""TraceFlow의 합성 정상 결과와 경계·장애 시 수량 보존을 검증한다."""
import pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from trace import *


class Rules(unittest.TestCase):
    def test_boundary(self):
        receipt=dict(lots=[dict(code="B1A",qty=50)],after=1,supplier="농장")
        report=trace(0,[(2,18),(1,18),(2,18)],[receipt],10)
        self.assertEqual(report["unknown"],[[1,8]])
        self.assertEqual(recall(report,"B1A"),dict(code="B1A",orders=[[2,18]],hold=32))

    def test_mismatch(self):
        with self.assertRaises(ValueError):
            trace(1,[(1,100),(1,200)],[],3000)
        with self.assertRaises(ValueError):
            recall(trace(0,[],[],10),"P0")
