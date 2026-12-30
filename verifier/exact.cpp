// Exact 0-1 cover feasibility via branching on one radius block at a time.
// Relax ignition legality. Infeasibility still excludes every legal sequence.
#include <bitset>
#include <cstdio>
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <vector>
using namespace std;
template<int N,int K> struct Solve {
 using B=bitset<N*N>;
 vector<B> balls[K];
 unsigned long long visited[K]={};
 int pick[K]={};
 bool go(int r,B left){
   ++visited[r];
   if(r==0)return left.count()<=1;
   int limit=(2*r*r*r+r)/3;
   for(int v=0;v<N*N;v++){
     if(r==K-2 && (v/N>N/2 || v%N>v/N))continue;
     auto rest=left & ~balls[r][v];
     if((int)rest.count()>limit)continue;
     pick[r]=v;
     if(go(r-1,rest))return true;
   }
   return false;
 }
 void run(){
   for(int r=0;r<K;r++)for(int v=0;v<N*N;v++){
     B b;
     for(int u=0;u<N*N;u++){
       int x=abs(v/N-u/N),y=abs(v%N-u%N);
       if(min(x,N-x)+min(y,N-y)<=r)b.set(u);
     }
     balls[r].push_back(b);
   }
   bool sat=go(K-2,~balls[K-1][0]);
   printf("T%d k=%d %s nodes_by_radius",N,K,sat?"COVER":"NO_COVER");
   for(int i=K-2;i>=0;i--)printf(" %llu",visited[i]);
   puts("");fflush(stdout);
   if(sat)exit(1);
 }
};
int main(){
 Solve<9,5>().run();Solve<12,6>().run();Solve<15,7>().run();
 Solve<22,9>().run();Solve<34,12>().run();Solve<18,8>().run();
}
