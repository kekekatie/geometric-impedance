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



void dump(FILE*o,const char*nm,const W&a,const W&b,int s1,int e1,vector<int>&ia,vector<int>&ib,vector<int>&m){V P=a.t[s1].c,Q=a.t[e1].c;double L=hypot(Q.x-P.x,Q.y-P.y),cx=(Q.x-P.x)/L,sy=(Q.y-P.y)/L;
 fprintf(o,"{\"name\":\"%s\",\"L\":%.6f,\"m\":[",nm,L);for(size_t k=0;k<m.size();k++)fprintf(o,"%s%d",k?",":"",m[k]);fprintf(o,"]");
 int wi=0;for(const W*w:{&a,&b}){vector<int>&id=wi?ib:ia;const W*ot=wi?&a:&b;fprintf(o,",\"%c\":{\"path\":[",'A'+wi);map<int,int>pos;for(size_t k=0;k<id.size();k++)pos[id[k]]=k;vector<int>keep;map<int,int>nw;
  for(int i=0;i<(int)w->t.size();i++){V c=w->t[i].c;double X=(c.x-P.x)*cx+(c.y-P.y)*sy,Y=-(c.x-P.x)*sy+(c.y-P.y)*cx;if(X>-3&&X<L+3&&fabs(Y)<4){nw[i]=keep.size();keep.push_back(i);}}
  for(size_t k=0;k<id.size();k++)fprintf(o,"%s%d",k?",":"",nw[id[k]]);fprintf(o,"],\"tris\":[");for(size_t k=0;k<keep.size();k++){const Tr&t=w->t[keep[k]];fprintf(o,"%s[%d,%d",k?",":"",t.t,(int)ot->id.count(t.k));for(int u=0;u<3;u++){V v=t.v[u];fprintf(o,",%.5f,%.5f",(v.x-P.x)*cx+(v.y-P.y)*sy,-(v.x-P.x)*sy+(v.y-P.y)*cx);}fprintf(o,"]");}fprintf(o,"]}");wi++;}
 fprintf(o,"}");}
int main(){double R=16,S=12;mt19937_64 r(5);uniform_real_distribution<double>u(0,1);for(int j=0;j<5;j++)d[j]={cos(2*PI*j/5),sin(2*PI*j/5)};
 double best7=1e9,best8=1e9;string s7,s8;map<string,long>k8;
 for(int f=0;f<60;f++){double A=u(r),B=u(r),th=2*PI*u(r),q=.03+.3*u(r),A2=A+q*cos(th),B2=B+q*sin(th);array<double,5>g,h;for(int j=0;j<5;j++){double c=cos(4*PI*j/5),s=sin(4*PI*j/5);g[j]=A*c+B*s;h[j]=A2*c+B2*s;}
  W a=build(g,R+4),b=build(h,R+4);vector<pair<int,int>>c;for(int i=0;i<(int)a.t.size();i++){auto it=b.id.find(a.t[i].k);if(it!=b.id.end()&&hypot(a.t[i].c.x,a.t[i].c.y)<S)c.push_back({i,it->second});}
  vector<char>x,y;vector<int>ia,ib;for(size_t i=0;i<c.size();i++)for(size_t j=i+1;j<c.size();j++){if(!trace(a,c[i].first,c[j].first,x,2e-2,&ia)||!trace(b,c[i].second,c[j].second,y,2e-2,&ib))continue;if(x==y||x.size()!=y.size())continue;vector<int>m;int s=0;for(size_t k=0;k<x.size();k++)if(x[k]!=y[k]){m.push_back(k);s+=x[k]-y[k];}
   if(s)continue;double len=x.size()+0.0;
   if(m.size()==2&&m[1]-m[0]==7){double sc=fabs(len-13);if(sc<best7){best7=sc;char*p;size_t n;FILE*o=open_memstream(&p,&n);dump(o,"seven",a,b,c[i].first,c[j].first,ia,ib,m);fclose(o);s7=p;free(p);}}
   for(size_t k=0;k+1<m.size();k++)if(m[k+1]-m[k]==8&&x[m[k]]!=x[m[k+1]]){string key=to_string(m.size())+" mismatches";k8[key]++;double sc=100*m.size()+fabs(len-14);if(sc<best8){best8=sc;char*p;size_t n;FILE*o=open_memstream(&p,&n);dump(o,"eight",a,b,c[i].first,c[j].first,ia,ib,m);fclose(o);s8=p;free(p);}break;}}}
 for(auto&q:k8)fprintf(stderr,"%s: %ld\n",q.first.c_str(),q.second);printf("[%s,%s]",s7.c_str(),s8.c_str());}
