from pathlib import Path
import subprocess,sys,tempfile
root=Path(__file__).resolve().parent
def cut(s,a,b): return s[s.index(a):s.index(b,s.index(a))]
dev=root/'ml-dev'
src=(dev/'fork/src/filmroll.c').read_text(encoding='utf8')
ui=(dev/'filmos/fos_shelf.c').read_text(encoding='utf8')
f=(dev/'filmos/fos_film.c').read_text(encoding='utf8')
h=(dev/'filmos/fos.h').read_text(encoding='utf8')
assert 'open_ui(FOS_OPEN_HOME)' not in src and 'if (key == MODULE_KEY_PLAY) return 1;' in src
assert 'start_loading();\n            loading = 0;\n            ui_leave();' in ui
assert 'load_roll(' not in cut(src,'case FA_LOAD:', 'case FA_REWIND:')
assert 'lens_set_rawiso' not in cut(src,'static int apply_film','/* Exposure simulation')
code="""
typedef unsigned char uint8_t; enum {RAMP_GRAY,RAMP_METAL,RAMP_AMBER,RAMP_RED,RAMP_ORANGE};
#define COERCE(x,l,h) ((x)<(l)?(l):(x)>(h)?(h):(x))
#define CONFIG_PROP_REQUEST_CHANGE 1
#define PROP_PICTURE_STYLE 1
static int vals[8];
void NotifyBox(int t,const char *m){}
int prop_request_change_wait(int key,int *p,int size,int timeout){vals[0]=*p;return 1;}
void msleep(int ms){}
"""
for i,name in enumerate('contrast sharpness saturation color_tone kelvin wbs_gm wbs_ba'.split(),1):
 code+='void lens_set_%s(int v){vals[%d]=v;}\n'%(name,i)
code+=cut(h,'#define PS_STANDARD','extern const struct fos_film *')
code+=cut(f,'static const struct fos_label ane0','int fos_nfilms =')+'int fos_nfilms = NBUILTIN;\n'
code+=cut(src,'static int apply_film','/* Exposure simulation')
code+="""
static int ui_running, lv=1, half, movie, job=1, film_sel, browsing, dial_idle, dial_pause, ane_step, ane_busy;
#define display_idle() 1
#define shooting_screen() 1
#define film_movie_mode() movie
#define get_halfshutter_pressed() half
#define job_state_ready_to_take_pic() job
#define ane_status(...) ((void)0)
#define NotifyBox(...) ((void)0)
"""
code+=cut(src,'static int ane_ready(void)','/* Point & Shoot:')+cut(src,'static void ane_tick(void)','static unsigned int lv_key(')
code+="""
int test(void){
 ane_step=-1;ane_tick();if(film_sel!=17)return 6;
 ane_step=1;ane_tick();if(film_sel!=0)return 7;
 for(int j=0;j<5;j++){
   half=j==0;movie=j==1;job=j!=2;lv=j!=3;ui_running=j==4;
   ane_step=1;ane_tick();if(film_sel||ane_step||ane_busy)return 8;
 }
 if(NBUILTIN!=18)return 1;
 for(int i=0;i<NBUILTIN;i++){
  apply_film(i);
  const struct fos_film *p=&builtin[i];
  if(vals[0]!=p->picstyle||vals[1]!=p->contrast||vals[2]!=p->sharpness||vals[5]!=p->kelvin||vals[6]!=p->wbs_gm||vals[7]!=p->wbs_ba)return 2;
  if(vals[0]!=PS_MONO && (vals[3]!=p->saturation||vals[4]!=p->color_tone))return 3;
  if(vals[5]<2500||vals[5]>10000||vals[2]<0||vals[2]>7)return 4;
  for(int j=0;j<i;j++){
   const struct fos_film *q=&builtin[j];
   if(p->picstyle==q->picstyle&&p->contrast==q->contrast&&p->saturation==q->saturation&&p->sharpness==q->sharpness&&p->color_tone==q->color_tone&&p->kelvin==q->kelvin&&p->wbs_gm==q->wbs_gm&&p->wbs_ba==q->wbs_ba)return 5;
  }
 }
 return 0;
}
"""
with tempfile.TemporaryDirectory(dir=root.parent) as tmp:
 p=Path(tmp)/'test.c'; p.write_text(code,encoding='utf8')
 w=p.with_suffix('.wasm')
 subprocess.run([sys.argv[1],'cc','-target','wasm32-freestanding','-O2','-nostdlib','-Wl,--no-entry','-Wl,--export=test',str(p),'-o',str(w)],check=True)
 subprocess.run(['node','-e',"const mod=new WebAssembly.Module(require('fs').readFileSync(process.argv[1]));process.exit(new WebAssembly.Instance(mod).exports.test())",str(w)],check=True)
print('18 JPEG recipes: OK (mock Canon calls)')

