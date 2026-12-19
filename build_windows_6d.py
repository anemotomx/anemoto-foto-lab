from pathlib import Path
import subprocess as sp,shutil,os
root=Path.cwd()
ml=next(root.glob('magiclantern*'))
gcc=next(root.glob('arm-gnu*'))/'bin'
def tool(cmd,*args):
 return sp.check_output([gcc/('arm-none-eabi-'+cmd+'.exe'),*args],text=True)
d=root/'module07';d.mkdir(exist_ok=True);os.chdir(d)
dev=root/'mfilm/ml-dev'
for src in (dev/'filmos',dev/'fork/src'):
 for p in src.glob('*.[ch]'): shutil.copyfile(p,p.name)
Path('build').mkdir(exist_ok=True)
Path('build/module_strings.h').write_text('''
static char ane_name[] MODULE_STRINGS_SECTION="Name";
static char ane_title[] MODULE_STRINGS_SECTION="Anemoto Film Fotolab";
static char ane_license[] MODULE_STRINGS_SECTION="License";
static char ane_gpl[] MODULE_STRINGS_SECTION="GPL";
#define MODULE_STRINGS() MODULE_STRINGS_START() MODULE_STRING(ane_name,ane_title) MODULE_STRING(ane_license,ane_gpl) MODULE_STRINGS_END()
''')
Path('fos_version.h').write_text('#define MFILM_VERSION "A0.4"\n')
flags='-Os -D__ARM__ -nostdlib -Wall -Wextra -Werror-implicit-function-declaration -Wno-unused-parameter -Wno-unused-function -Wno-format -fomit-frame-pointer -fno-strict-aliasing -ffast-math -fsingle-precision-constant -fno-builtin-printf -fno-common -fno-extended-identifiers -std=gnu99 -DCONFIG_MAGICLANTERN=1 -DCONFIG_DEBUGMSG=0 -march=armv5te -mlong-calls -DMODULE -DMODULE_NAME=filmos -DCONFIG_6D=1 -DCONFIG_6D_116=1 -DCONFIG_FW_VERSION=116 -I.'.split()+['-I'+str(ml/q) for q in ('include','src','platform/6D.116','platform/6D.116/include')]
objs='filmroll fos_gfx fos_film fos_ui fos_shelf fos_pages fos_hud fos_print fos_nodark'.split()
for o in objs: tool('gcc',*flags,'-c',o+'.c','-o',o+'.o')
tool('ld','-r','-o','filmos.mo',*[o+'.o' for o in objs],tool('gcc','-march=armv5te','-print-libgcc-file-name').strip())
tool('strip','--strip-debug','--strip-unneeded','--discard-all','--discard-locals','filmos.mo')
tool('objcopy','--wildcard','--keep-global-symbol=__module_*','--keep-global-symbol=filmos_key_used','--keep-global-symbol=filmos_menu_open','--keep-global-symbol=filmos_overlays',*['--remove-section='+x for x in ('.ARM.exidx*','.rel.ARM.exidx*','.ARM.extab*','.rel.ARM.extab*')],'filmos.mo')
sym={l.split()[1] for l in (root/'base/ML/modules/6D_116.sym').read_text().splitlines() if len(l.split())>1}
needed={l.split()[-1] for l in tool('nm','-u','filmos.mo').splitlines()}
print('missing',needed-sym)
print(tool('nm','-g','--defined-only','filmos.mo')[:500])

assert not needed-sym
assert not sym & {l.split()[-1] for l in tool('nm','-g','--defined-only','filmos.mo').splitlines()}
assert '.ARM.ex' not in tool('readelf','-SW','filmos.mo')
def rel(p): return {l.split()[2] for l in tool('readelf','-rW',p).splitlines() if 'R_ARM_' in l}
print('new relocations',rel('filmos.mo')-rel(root/'base/ML/modules/filmos.mo'))
print('native imports',len(needed))
