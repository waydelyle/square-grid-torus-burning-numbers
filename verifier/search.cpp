// C++20. Integer min-conflicts search for the binary ball cover model.
// Arguments: G|T side k seed restarts moves. Output is emitted only on success.
#include <algorithm>
#include <vector>
#include <iostream>
#include <random>
#include <cstdlib>
#include <cassert>
#include <cstdint>
using namespace std;
struct P{int x,y;};
int n,k; bool tor;
int idx(P p){return p.x*n+p.y;}
int wrap(int a){return a<0?a+n:a>=n?a-n:a;}
int diff(int x,int y){int d=abs(x-y);return tor?min(d,n-d):d;}
int dist(P a,P b){return diff(a.x,b.x)+diff(a.y,b.y);}
int main(int argc,char**argv){
 if(argc!=7)return 2;
 tor=*argv[1]=='T';n=atoi(argv[2]);k=atoi(argv[3]);mt19937 rnd(atoi(argv[4]));
 int reps=atoi(argv[5]),moves=atoi(argv[6]);
 assert(k>=3 && n>=3 && k-1< n && k<50);
 auto R=[&](unsigned m){return int((uint64_t(rnd())*m)>>32);};
 vector<vector<vector<int>>> cells(k,vector<vector<int>>(n*n));
 for(int x=0;x<n;x++)for(int y=0;y<n;y++){
   P a{x,y};
   for(int dx=1-k;dx<k;dx++) for(int dy=abs(dx)+1-k;dy<k-abs(dx);dy++){
     int u=x+dx,v=y+dy;
     if(tor){if(dx*2>=n||dy*2>=n||dx*2< -n||dy*2< -n)continue;u=wrap(u);v=wrap(v);}
     if(u<0||v<0||u>=n||v>=n)continue;
     for(int r=abs(dx)+abs(dy);r<k;r++)cells[r][idx(a)].push_back(u*n+v);
   }
 }
 vector<int> count(n*n),pos(n*n),holes(n*n);
 vector<P> p(k);
 int h=0,best=n*n+1;
 auto add=[&](int r,P a){
    for(int v:cells[r][idx(a)])if(++count[v]==1){int w=holes[--h];holes[pos[v]]=w;pos[w]=pos[v];}
 };
 auto del=[&](int r,P a){
    for(int v:cells[r][idx(a)])if(--count[v]==0){pos[v]=h;holes[h++]=v;}
 };
 auto emit=[&](){
   // Replace any unnecessary illegal source with a vertex still unlit.
   for(int i=k-1;i>=0;--i){
     auto ok=[&](P a){for(int j=i+1;j<k;j++)if(dist(a,p[j])<j-i)return false;return true;};
     if(!ok(p[i])){
       int t=0;while(t<n*n&&!ok({t/n,t%n}))++t;
       if(t==n*n)return false;
       p[i]={t/n,t%n};
     }
   }
   for(int v=0;v<n*n;v++){
     bool lit=false;for(int j=0;j<k;j++)lit|=dist({v/n,v%n},p[j])<=j;
     assert(lit);
   }
   cout<<argv[1]<<' '<<n<<' '<<k<<'\n';
   for(int j=k-1;j>=0;--j)cout<<p[j].x<<' '<<p[j].y<<'\n';
   return true;
 };
 for(int rep=0;rep<reps;rep++){
   fill(count.begin(),count.end(),0);h=n*n;
   for(int i=0;i<h;i++)holes[i]=pos[i]=i;
   for(int j=k-1;j>=0;j--){
      p[j]=tor&&j==k-1?P{0,0}:P{R(n),R(n)};
      add(j,p[j]);
   }
   int temp=0;
   for(int step=0;step<moves;step++){
     if(h<best){best=h;cerr<<rep<<' '<<step<<' '<<best<<'\n';}
     if(!h){if(emit())return 0;break;}
     // Integer acceptance probability (temp/(temp+1000)) per extra hole.
     if(step%100==0){
        int s=1000-(1000LL*step/moves);
        temp=50+int(1LL*(n*100+1000)*s*s/1000000);
     }
     int r=R(k-tor),type=R(100),r2=-1;
     P a=p[r],b=a;
     if(type<64){
       int dx=R(3)-1,dy=R(3)-1;
       if(!dx&&!dy)continue;
       int t=type<54?1:2+R(3);
       b={a.x+dx*t,a.y+dy*t};
     }else if(type<82){
       r2=type<75?(r+1)%(k-tor):R(k-tor);
       if(r==r2)continue;
       b=p[r2];
     }else{
       if(type<94){r=R(min(5,k-tor));a=p[r];}
       int z=holes[R(h)];
       b={z/n,z%n};
       if(type<98){int dx=R(2*r+1)-r,dy=R(2*(r-abs(dx))+1)-(r-abs(dx));b.x+=dx;b.y+=dy;}
     }
     if(tor)b={wrap(b.x),wrap(b.y)};
     if(min(b.x,b.y)<0||max(b.x,b.y)>=n)continue;
     int before=h;
     del(r,a);add(r,b);
     if(r2>=0){del(r2,b);add(r2,a);}
     bool take=true;
     for(int t=before;t<h;t++)if(R(temp+1000)>=temp){take=false;break;}
     if(take){p[r]=b;if(r2>=0)p[r2]=a;}
     else{del(r,b);add(r,a);if(r2>=0){del(r2,a);add(r2,b);}}
   }
 }
 return 1;
}
