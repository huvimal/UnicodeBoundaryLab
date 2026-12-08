import unicodedata
from common import *

def run():
    fixtures=[('fullwidth','ＡＣＣＯＵＮＴ','ACCOUNT'),('combining','Cafe\u0301','Caf\u00e9'),('zero_width','pass\u200bword','password'),('confusable','p\u0430ssword','password'),('circled','\u2460','1')]
    rows=[]
    for name,a,b in fixtures:
        na=unicodedata.normalize('NFKC',a);nb=unicodedata.normalize('NFKC',b)
        rows.append({'case':name,'input_codepoints':[len(a),len(b)],'nfkc_equal':na==nb,'word_tokens_equal':wordset(na)==wordset(nb)})
    return {'cases':rows,'checks':[check(rows[0]['nfkc_equal'] and rows[1]['nfkc_equal'],'Width and canonical combining variations normalize'),check(not rows[3]['nfkc_equal'],'Cyrillic confusable is not silently equated')],
            'scope':'Authored Unicode normalization/token-boundary counterexamples using Python Unicode data. Not language identification, grapheme segmentation or a universal spoofing filter.'}
