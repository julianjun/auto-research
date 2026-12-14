from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
root=Path('scratch/dense-fm-plan').resolve()
path=root/sys.argv[1]
with sync_playwright() as api:
    exe=next((Path.home()/'.cache/ms-playwright').glob('chromium_headless_shell-*/*/chrome-headless-shell'))
    browser=api.chromium.launch(headless=True,executable_path=str(exe))
    ctx=browser.new_context(offline=True,viewport={'width':1350,'height':960})
    page=ctx.new_page()
    errors=[]
    page.on('pageerror',lambda exc:errors.append(str(exc)))
    page.goto(path.as_uri())
    assert page.locator('#scores tr').count()==5,errors
    page.screenshot(path=str(root/'reader-check.png'))
    combos=page.evaluate('''() => {
      let count=0;
      for (let i=0;i<runs.length;i++){
        switchRun(i);
        for(let pair of Object.keys(runs[i].pairs)){
          $('pair').value=pair;changePair();
          for(let k of Object.keys(runs[i].pairs[pair].rows)){
            $('kind').value=k;
            for(let [size,ref] of [['S','DINOv2'],['B','DINOv3']]){
              $('size').value=size;$('ref').value=ref;
              for(let m of Object.keys(runs[i].pairs[pair].metrics)){
                $('metric').value=m;render();
                if($('scores').rows.length!==5 || $('galleries').querySelectorAll('a').length!==2 ||
                   /NaN|undefined/.test($('scores').textContent)) throw new Error(pair+' '+k+' '+m);
                count++;
              }
            }
          }
        }
      }return count
    }''')
    page.set_viewport_size({'width':390,'height':844})
    page.evaluate('switchRun(0)')
    assert page.evaluate('document.documentElement.scrollWidth')<=390
    assert not errors,errors
    print('Verified offline controls',combos,'and phone width')
    ctx.close();browser.close()
