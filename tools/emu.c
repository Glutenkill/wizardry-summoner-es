// emu rom out_prefix script   (script: lineas "frames teclas(hex)" ; "S nombre" captura ; "D nombre" vuelca VRAM/IWRAM/EWRAM/PAL)
#include <mgba/flags.h>
#include <mgba/core/core.h>
#include <mgba/core/config.h>
#include <mgba/core/log.h>
#include <mgba/core/serialize.h>
#include <mgba-util/vfs.h>
#include <mgba/internal/arm/arm.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
static void nolog(struct mLogger*l,int c,enum mLogLevel v,const char*f,va_list a){}
static struct mLogger L={.log=nolog};
static color_t buf[240*160];
int main(int n,char**v){mLogSetDefaultLogger(&L);
 struct mCore*c=mCoreFind(v[1]);c->init(c);mCoreInitConfig(c,NULL);c->setVideoBuffer(c,buf,240);
 mCoreLoadFile(c,v[1]);c->reset(c);
 FILE*s=fopen(v[3],"r");char ln[256];
 while(fgets(ln,256,s)){char nm[128];int f;unsigned k;char p[400];
  if(ln[0]=='S'&&sscanf(ln+1,"%s",nm)==1){snprintf(p,400,"%s%s.ppm",v[2],nm);FILE*o=fopen(p,"wb");fprintf(o,"P6 240 160 255\n");for(int i=0;i<38400;i++)fwrite(&buf[i],1,3,o);fclose(o);}
  else if(ln[0]=='B'){unsigned ad;int fr;sscanf(ln+1,"%x %d",&ad,&fr);unsigned old=c->busRead16(c,ad);int f0=c->frameCounter(c);struct ARMCore*a=c->cpu;int nn=0;while(c->frameCounter(c)-f0<fr){c->step(c);unsigned z=c->busRead16(c,ad);if(z!=old){printf("%x: %x->%x pc=%x lr=%x r0-7:",ad,old,z,a->gprs[15],a->gprs[14]);for(int q=0;q<8;q++)printf(" %x",a->gprs[q]);puts("");fflush(stdout);old=z;if(++nn>12)break;}}}
  else if((ln[0]=='W'||ln[0]=='L')&&sscanf(ln+1,"%s",nm)==1){struct VFile*f=VFileOpen(nm,ln[0]=='W'?(O_CREAT|O_TRUNC|O_RDWR):O_RDONLY);if(ln[0]=='W')mCoreSaveStateNamed(c,f,0);else mCoreLoadStateNamed(c,f,0);f->close(f);}
  else if(ln[0]=='D'&&sscanf(ln+1,"%s",nm)==1){struct{const char*e;unsigned a,z;}R[]={{"vram",0x6000000,0x18000},{"ewram",0x2000000,0x40000},{"iwram",0x3000000,0x8000},{"pal",0x5000000,0x400},{"io",0x4000000,0x60}};
   for(int r=0;r<5;r++){snprintf(p,400,"%s%s.%s",v[2],nm,R[r].e);FILE*o=fopen(p,"wb");for(unsigned i=0;i<R[r].z;i+=2){unsigned x=c->busRead16(c,R[r].a+i);fputc(x,o);fputc(x>>8,o);}fclose(o);}}
  else if(sscanf(ln,"%d %x",&f,&k)==2){c->setKeys(c,k);while(f--)c->runFrame(c);}}
 return 0;}
