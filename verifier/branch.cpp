// Branch on one translation of the largest diamond, up to grid symmetries.
// Every reported leaf is a direct integer dual certificate on the residual.
// Usage: ./branch n excluded_k max_iters [seed_file]
#include <algorithm>
#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <cstdint>
#include <cstdlib>
using namespace std;
using I=int64_t;
int main(int argc,char**argv){
 if(argc<4)return 2;
 int n=atoi(argv[1]),k=atoi(argv[2]),iters=atoi(argv[3]);
 int m=n*n,s=2*(n+k)+2;
 vector<I> init(m),W(m),A(s*s),vel(m);
 vector<int> pos(m),active(m),cnt(m),at(k);
 string seed_path=argc>=5?string(argv[4]):("certificates/seed"+to_string(n)+".txt");
 ifstream in(seed_path);
 if(!in&&argc<5)in.open("seed"+to_string(n)+".txt");
 for(int i=0;i<m;i++){
   if(!(in>>init[i]))return 2;
   int x=i/n,y=i%n;
   pos[i]=(x+y+k)*s+x-y+n+k;
 }
 int fails=0,passes=0,total=0;
 for(int x=0;x<=(n-1)/2;x++)for(int y=x;y<=(n-1)/2;y++){
   for(int i=0;i<m;i++){
     active[i]=abs(i/n-x)+abs(i%n-y)>=k;
     W[i]=init[i]*active[i];vel[i]=0;
   }
   I best=-1000000000000LL;
   for(int t=0;t<=iters;t++){
     fill(A.begin(),A.end(),0);
     I gap=0;
     for(int i=0;i<m;i++)gap+=(A[pos[i]]=W[i]);
     for(int u=1;u<s;u++){
        I p=0;
        for(int v=u*s;v<(u+1)*s;v++){p+=A[v];A[v]=A[v-s]+p;}
     }
     for(int r=0;r<k-1;r++){
        I hi=-1;
        for(int i=0;i<m;i++){
           int z=pos[i];
           I a=A[z+r*s+r]+A[z-(r+1)*s-r-1]-A[z+r*s-r-1]-A[z-(r+1)*s+r];
           if(a>hi){hi=a;at[r]=i;}
        }
        gap-=hi;
     }
     best=max(gap,best);
     if(gap>0){
       cout<<x<<' '<<y<<' '<<t<<' '<<gap;
       if(t)for(I a:W)cout<<' '<<a;
       cout<<'\n';++passes;total+=t;
       break;
     }
     if(t==iters){cerr<<x<<' '<<y<<" unresolved "<<best<<'\n';++fails;break;}
     fill(cnt.begin(),cnt.end(),0);
     for(int r=0;r<k-1;r++){
       int u=at[r]/n,v=at[r]%n;
       for(int j=max(0,u-r);j<=min(n-1,u+r);j++){
          int d=r-abs(j-u);
          for(int l=max(0,v-d);l<=min(n-1,v+d);l++)cnt[j*n+l]++;
       }
     }
     I learning=2000000/(100+t);
     for(int i=0;i<m;i++)if(active[i]){
       vel[i]=vel[i]*9/10+(1-cnt[i])*learning;
       W[i]=max<I>(0,W[i]+vel[i]);
     }
   }
 }
 cerr<<"G"<<n<<" proven="<<passes<<" unresolved="<<fails<<" iterations="<<total<<'\n';
 return fails!=0;
}
