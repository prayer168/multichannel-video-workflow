"""check_screen_text.py — 畫面文字關卡：掃描場景程式裡會出現在畫面上的字串。
用法：python check_screen_text.py <scenes.js> [更多檔案]。畫面不得出現「模擬」「示意」；出現「實測」時提醒確認真的有實測。有違規回傳 1。"""
import re,sys
bad=0
for f in sys.argv[1:]:
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        l=re.sub(r'(^|\s)//.*$','',l)
        for m in re.finditer(r"'((?:[^'\\]|\\.)*)'|`([^`]*)`|\"([^\"]*)\"",l):
            s=next(x for x in m.groups() if x is not None)
            if re.search('模擬|示意',s): bad=1;print(f'✗ {f}:{i} 「{s[:40]}」')
            elif '實測' in s: print(f'！ {f}:{i} 「{s[:40]}」請確認真的有實測紀錄')
print('未通過' if bad else '畫面文字通過');sys.exit(bad)
