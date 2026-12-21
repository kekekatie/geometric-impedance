#include <bits/stdc++.h>
using namespace std; typedef array<int,5> K; typedef array<K,3> TK; const double PI=acos(-1.0);
struct V{double x,y;}; V d[5];
V pos(const K&k){V p{0,0};for(int j=0;j<5;j++){p.x+=k[j]*d[j].x;p.y+=k[j]*d[j].y;}return p;}
struct Tr{TK k;V v[3];int t;int nb[3];V c;};
struct W{vector<Tr>t;map<TK,int>id;};
W build(array<double,5>g,double R){W w;int M=(int)(R/2.5)+4;
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)for(int a=-M;a<=M;a++)for(int b=-M;b<=M;b++){
  double det=d[i].x*d[j].y-d[i].y*d[j].x,r=a-g[i],s=b-g[j];V x{(r*d[j].y-s*d[i].y)/det,(d[i].x*s-d[j].x*r)/det};
  K k;for(int l=0;l<5;l++)k[l]=l==i?a:l==j?b:(int)ceil(d[l].x*x.x+d[l].y*x.y+g[l]);
  K p=k,q=k,h=k;p[i]++;q[j]++;h[i]++;h[j]++;V c=pos(k),e=pos(h);if(hypot((c.x+e.x)/2,(c.y+e.y)/2)>R)continue;
  int thin=((j-i)==2||(j-i)==3);
  for(K m:{p,q}){Tr t;t.k={k,m,h};t.t=thin;for(int u=0;u<3;u++)t.v[u]=pos(t.k[u]);t.c={(t.v[0].x+t.v[1].x+t.v[2].x)/3,(t.v[0].y+t.v[1].y+t.v[2].y)/3};w.id[t.k]=w.t.size();w.t.push_back(t);}}
 map<pair<K,K>,vector<pair<int,int>>>e;for(int i=0;i<(int)w.t.size();i++)for(int u=0;u<3;u++){K a=w.t[i].k[u],b=w.t[i].k[(u+1)%3];if(b<a)swap(a,b);w.t[i].nb[u]=-1;e[{a,b}].push_back({i,u});}
 for(auto&q:e){if(q.second.size()==2){auto a=q.second[0],b=q.second[1];w.t[a.first].nb[a.second]=b.first;w.t[b.first].nb[b.second]=a.first;}else if(q.second.size()>2){puts("BAD edge");exit(1);}}
 return w;}
bool trace(const W&w,int s,int e,vector<char>&o,double eps,vector<int>*ids=0){o.clear();if(ids)ids->clear();V P=w.t[s].c,Q=w.t[e].c;double dx=Q.x-P.x,dy=Q.y-P.y,L=hypot(dx,dy);int c=s,from=-1;
 for(int n=0;n<400;n++){o.push_back(w.t[c].t);if(ids)ids->push_back(c);double h[3];for(int u=0;u<3;u++){h[u]=(dx*(w.t[c].v[u].y-P.y)-dy*(w.t[c].v[u].x-P.x))/L;if(fabs(h[u])<eps)return false;}
  if(c==e)return true;int nx=-1;for(int u=0;u<3;u++){int v=(u+1)%3;if((h[u]>0)!=(h[v]>0)){double f=h[u]/(h[u]-h[v]);double X=w.t[c].v[u].x+f*(w.t[c].v[v].x-w.t[c].v[u].x)-P.x,Y=w.t[c].v[u].y+f*(w.t[c].v[v].y-w.t[c].v[u].y)-P.y;double a=(X*dx+Y*dy)/L;
   double cx=0;int nb=w.t[c].nb[u];if(n==0?a>0:nb!=from){if(nb<0)return false;nx=nb;}}}
  if(nx<0)return false;from=c;c=nx;}
 return false;}


int main(int ac,char**av){double R=atof(av[1]),S=atof(av[2]);int F=atoi(av[3]);mt19937_64 r(atoi(av[4]));uniform_real_distribution<double>u(0,1);
 for(int j=0;j<5;j++)d[j]={cos(2*PI*j/5),sin(2*PI*j/5)};
 map<int,long>sIn,solo,cons,shut;map<int,set<int>>ff;map<int,map<string,long>>pt;map<int,map<int,long>>comp;long walks=0;
 for(int f=0;f<F;f++){double A=u(r),B=u(r),th=2*PI*u(r),q=.03+.42*u(r),A2=A+q*cos(th),B2=B+q*sin(th);array<double,5>g,h;for(int j=0;j<5;j++){double c=cos(4*PI*j/5),s=sin(4*PI*j/5);g[j]=A*c+B*s;h[j]=A2*c+B2*s;}
  W a=build(g,R+4),b=build(h,R+4);vector<pair<int,int>>c;for(int i=0;i<(int)a.t.size();i++){auto it=b.id.find(a.t[i].k);if(it!=b.id.end()&&hypot(a.t[i].c.x,a.t[i].c.y)<S)c.push_back({i,it->second});}
  vector<char>x,y;vector<int>ia,ib;
  for(size_t i=0;i<c.size();i++)for(size_t j=i+1;j<c.size();j++){if(!trace(a,c[i].first,c[j].first,x,1e-6,&ia)||!trace(b,c[i].second,c[j].second,y,1e-6,&ib))continue;walks++;
   if(x==y||x.size()!=y.size())continue;vector<int>m;int s=0;for(size_t k=0;k<x.size();k++)if(x[k]!=y[k]){m.push_back(k);s+=x[k]-y[k];}
   if(m.size()==2&&!s){int G=m[1]-m[0];solo[G]++;ff[G].insert(f);{bool in=false;for(int e=m[0];e<=m[1];e++)if(a.t[ia[e]].k==b.t[ib[e]].k)in=true;if(in)sIn[G]++;}if(G>7){string t;for(int k=m[0];k<=m[1];k++)t+=char(48+x[k]);t+="/";for(int k=m[0];k<=m[1];k++)t+=char(48+y[k]);pt[G][t]++;}}
   for(size_t k=0;k+1<m.size();k++)if(x[m[k]]!=x[m[k+1]]){int G=m[k+1]-m[k];cons[G]++;
     bool in=false;for(int e=m[k];e<=m[k+1];e++)if(a.t[ia[e]].k==b.t[ib[e]].k)in=true;if(!in)shut[G]++;
     if(G==8){int L=k?m[k]-m[k-1]:99,Rr=k+2<m.size()?m[k+2]-m[k+1]:99;comp[min(L,Rr)][0]++;}}}}
 printf("walks %ld\n gap: solo walks (fields) | any neighbouring opposite pair | with no shared tile between\n",walks);
 for(int G=1;G<60;G++)if(cons[G])printf("%d: %ld (%zu) | %ld | %ld\n",G,solo[G],ff[G].size(),cons[G],shut[G]);
 for(auto&q:solo)printf("solo %d: total %ld, with a shared tile between %ld\n",q.first,q.second,sIn[q.first]);
 puts("gap-8 pairs: distance to nearest other mismatch (99 = alone)");for(auto&q:comp)printf(" %d:%ld",q.first,q.second[0]);puts("");
 for(auto&q:pt){printf("gap %d patterns\n",q.first);for(auto&w:q.second)printf("  %s x%ld\n",w.first.c_str(),w.second);}
}