"""Educational one-dimensional regression tree split using squared error."""
import math
import statistics as st

def sse(y):
    if not y: raise ValueError("Empty node")
    m=st.mean(y)
    return sum((v-m)**2 for v in y)

def best_split(x,y,min_leaf=1):
    if len(x)!=len(y) or min_leaf<1 or len(x)<2*min_leaf:
        raise ValueError("Invalid data or leaf size")
    if not all(math.isfinite(v) for v in list(x)+list(y)):
        raise ValueError("Nonfinite data")
    pairs=sorted(zip(x,y));parent=sse(y);best=None
    for i in range(min_leaf,len(pairs)-min_leaf+1):
        if pairs[i-1][0]==pairs[i][0]:continue
        left=[v for _,v in pairs[:i]];right=[v for _,v in pairs[i:]]
        score=sse(left)+sse(right)
        threshold=pairs[i-1][0]+(pairs[i][0]-pairs[i-1][0])/2
        candidate=dict(threshold=threshold,left_mean=st.mean(left),right_mean=st.mean(right),sse=score,gain=parent-score)
        if best is None or score<best["sse"]:best=candidate
    return best

if __name__=="__main__":
    print(best_split([-3,-2,-1,1,2,3],[0,0,0,5,5,5]))
