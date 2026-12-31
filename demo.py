"""외부 계정이나 인프라 없이 실행하는 TraceFlow 합성 예제다."""
import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
from trace import *

print(recall(trace(0,[(1,180)],[],900),"B0"))
