// Light for each point: path traced, three kinds kept apart so the page can recolour them.
// in: ntri, tris (9f + albedo), npts, pts (pos3 nrm3).  out: ao, sky, sun, lamp per point
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <pthread.h>
typedef float f;typedef struct{f x,y,z;}v;
static v S(v a,v b){return(v){a.x-b.x,a.y-b.y,a.z-b.z};}static v A(v a,v b){return(v){a.x+b.x,a.y+b.y,a.z+b.z};}static v M(v a,f s){return(v){a.x*s,a.y*s,a.z*s};}
static f d(v a,v b){return a.x*b.x+a.y*b.y+a.z*b.z;}static v X(v a,v b){return(v){a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}static v U(v a){return M(a,1/sqrtf(d(a,a)+1e-20f));}
typedef struct{v a,e1,e2,n;f al;}tri;typedef struct{v lo,hi;int l,n;}node;
static tri*T;static int nT,nN;static node*B;static f*P,*O;static int nP,SP;static v SUN,LP;static f LR;
static v lo_(v a,v b){return(v){fminf(a.x,b.x),fminf(a.y,b.y),fminf(a.z,b.z)};}static v hi_(v a,v b){return(v){fmaxf(a.x,b.x),fmaxf(a.y,b.y),fmaxf(a.z,b.z)};}
static int ax;static f cen(const tri*t){f*a=(f*)&t->a,*b=(f*)&t->e1,*c=(f*)&t->e2;return a[ax]+(b[ax]+c[ax])/3;}static int cmp(const void*a,const void*b){f x=cen(a),y=cen(b);return x<y?-1:x>y;}
static int build(int s,int n){int id=nN++;v lo={1e9,1e9,1e9},hi={-1e9,-1e9,-1e9},cl=lo,ch=hi;for(int i=s;i<s+n;i++){v a=T[i].a,b=A(a,T[i].e1),c=A(a,T[i].e2);lo=lo_(lo,lo_(a,lo_(b,c)));hi=hi_(hi,hi_(a,hi_(b,c)));v m=M(A(a,A(b,c)),1/3.f);cl=lo_(cl,m);ch=hi_(ch,m);}
 B[id].lo=lo;B[id].hi=hi;if(n<=4){B[id].l=s;B[id].n=n;return id;}v e=S(ch,cl);ax=e.x>e.y&&e.x>e.z?0:e.y>e.z?1:2;qsort(T+s,n,sizeof(tri),cmp);build(s,n/2);int r=build(s+n/2,n-n/2);B[id].l=r;B[id].n=0;return id;}
static int hit(v o,v D,f mx,f*tt,int any){v iv={1/D.x,1/D.y,1/D.z};int st[64],sp=0,h=-1;st[sp++]=0;f best=mx;while(sp){node*b=B+st[--sp];f a1=(b->lo.x-o.x)*iv.x,a2=(b->hi.x-o.x)*iv.x,b1=(b->lo.y-o.y)*iv.y,b2=(b->hi.y-o.y)*iv.y,c1=(b->lo.z-o.z)*iv.z,c2=(b->hi.z-o.z)*iv.z;
 f n=fmaxf(fmaxf(fminf(a1,a2),fminf(b1,b2)),fminf(c1,c2)),x=fminf(fminf(fmaxf(a1,a2),fmaxf(b1,b2)),fmaxf(c1,c2));if(x<0||n>x||n>best)continue;
 if(b->n){for(int i=b->l;i<b->l+b->n;i++){tri*t=T+i;v p=X(D,t->e2);f q=d(t->e1,p);if(fabsf(q)<1e-12f)continue;q=1/q;v s=S(o,t->a);f u=d(s,p)*q;if(u<0||u>1)continue;v r=X(s,t->e1);f w=d(D,r)*q;if(w<0||u+w>1)continue;f z=d(t->e2,r)*q;if(z>1e-4f&&z<best){best=z;h=i;if(any)return i;}}}
 else{st[sp++]=b->l;st[sp++]=(int)(b-B)+1;}}*tt=best;return h;}
static f R(unsigned*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return(*s>>8)*(1/16777216.f);}
static v hemi(v n,unsigned*s){f a=R(s)*6.2831853f,z=R(s),r=sqrtf(z);v t=fabsf(n.x)>.5f?(v){0,1,0}:(v){1,0,0},b=U(X(n,t));t=X(b,n);return U(A(A(M(t,r*cosf(a)),M(b,r*sinf(a))),M(n,sqrtf(1-z))));}
static f sunl(v p,v n,unsigned*s){v D={SUN.x+(R(s)-.5f)*.035f,SUN.y+(R(s)-.5f)*.035f,SUN.z+(R(s)-.5f)*.035f};D=U(D);f c=d(D,n),t;if(c<=0)return 0;return hit(p,D,50,&t,1)<0?c:0;}
static f lampl(v p,v n,unsigned*s){v r={R(s)*2-1,R(s)*2-1,R(s)*2-1};r=U(r);v D=S(A(LP,M(r,LR)),p);f q=d(D,D),l=sqrtf(q),t;D=M(D,1/l);f c=d(D,n);if(c<=0)return 0;if(hit(p,D,l-.002f,&t,1)>=0)return 0;return c/(q+.03f);}
static int nx=0;static pthread_mutex_t mu=PTHREAD_MUTEX_INITIALIZER;
static void*work(void*_){for(;;){pthread_mutex_lock(&mu);int s=nx;nx+=512;pthread_mutex_unlock(&mu);if(s>=nP)return 0;for(int i=s;i<s+512&&i<nP;i++){unsigned g=i*2654435761u+12345u;if(!g)g=1;f*q=P+i*6;v n={q[3],q[4],q[5]},p=A((v){q[0],q[1],q[2]},M(n,.0015f));f ao=0,sk=0,su=0,la=0;
 for(int k=0;k<SP;k++){su+=sunl(p,n,&g);la+=lampl(p,n,&g);v o=p,m=n;f w=1;for(int b=0;b<3;b++){v D=hemi(m,&g);f t;int h=hit(o,D,60,&t,0);if(!b){f a=h<0?1:fminf(1,t/.5f);ao+=a*(2-a);}if(h<0){sk+=w*(D.y>-.05f?1.f:.55f);break;}tri*r=T+h;w*=r->al;m=d(r->n,D)>0?M(r->n,-1):r->n;o=A(A(o,M(D,t)),M(m,.0015f));su+=w*sunl(o,m,&g);la+=w*lampl(o,m,&g);}}
 O[i*4]=ao/SP;O[i*4+1]=sk/SP;O[i*4+2]=su/SP;O[i*4+3]=la/SP;}}}
int main(int c,char**a){SP=atoi(a[3]);FILE*F=fopen(a[1],"rb");f h[8];fread(h,4,7,F);SUN=(v){h[0],h[1],h[2]};LP=(v){h[3],h[4],h[5]};LR=h[6];fread(&nT,4,1,F);T=malloc(sizeof(tri)*nT);for(int i=0;i<nT;i++){f t[10];fread(t,4,10,F);v p={t[0],t[1],t[2]},q={t[3],t[4],t[5]},r={t[6],t[7],t[8]};T[i]=(tri){p,S(q,p),S(r,p),{0},t[9]};T[i].n=U(X(T[i].e1,T[i].e2));}
 fread(&nP,4,1,F);P=malloc(24l*nP);O=malloc(16l*nP);fread(P,24,nP,F);fclose(F);B=malloc(sizeof(node)*nT*2);build(0,nT);pthread_t t[8];int nt=2;for(int i=0;i<nt;i++)pthread_create(t+i,0,work,0);for(int i=0;i<nt;i++)pthread_join(t[i],0);F=fopen(a[2],"wb");fwrite(O,16,nP,F);fclose(F);return 0;}
