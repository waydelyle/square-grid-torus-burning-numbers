// Standalone verifier for weighted grid obstructions. No solver headers.
// Input: ./check_grid n excluded_rounds weights.txt [branch.txt]
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using Z=long long;
void need(bool b){if(!b){fprintf(stderr,"REJECT grid proof\n");exit(1);}}
int main(int argc,char**argv){
 need(argc==4||argc==5);
 int n=atoi(argv[1]),k=atoi(argv[2]);
 need(n>=3&&n<=100&&k>0&&k<=32);
 ifstream base(argv[3]),proof;
 vector<Z> init(n*n);
 for(auto &a:init)need(bool(base>>a)&&a>=0&&a<=1000000000);
 string line;
 need(!(base>>line));
 bool split=argc==5;
 if(split)proof.open(argv[4]);
 vector<int> cases(n*n,0);
 Z smallest=1LL<<60;
 int num=0;
 do{
    vector<Z>w=init;
    int x=-1,y=-1,t=0;
    Z claim=0;
    if(split){
       need(bool(getline(proof,line)));
       istringstream row(line);
       need(bool(row>>x>>y>>t>>claim));
       need(0<=x&&x<=y&&y<=(n-1)/2&&t>=0&&claim>0);
       need(++cases[x*n+y]==1);
       if(t>0)for(auto &a:w)need(bool(row>>a)&&a>=0&&a<=1000000000);
       string rest;need(!(row>>rest));
       for(int i=0;i<n;i++)for(int j=0;j<n;j++)
          if(abs(i-x)+abs(j-y)<k)w[i*n+j]=0;
    }
    // Direct row sums in the original grid. Compute every possible ball.
    vector<vector<Z>> p(n,vector<Z>(n+1));
    Z mass=0;
    for(int i=0;i<n;i++){
       for(int j=0;j<n;j++)p[i][j+1]=p[i][j]+w[i*n+j];
       mass+=p[i][n];
    }
    Z budget=0;
    for(int r=0;r<k-int(split);r++){
       Z best=0;
       for(int i=0;i<n;i++)for(int j=0;j<n;j++){
          Z sum=0;
          for(int a=max(0,i-r);a<=min(n-1,i+r);a++){
             int half=r-abs(a-i);
             sum+=p[a][min(n,j+half+1)]-p[a][max(0,j-half)];
          }
          best=max(best,sum);
       }
       budget+=best;
    }
    need(mass>budget);
    if(split)need(mass-budget==claim);
    else printf("mass=%lld budget=%lld ",mass,budget);
    smallest=min(smallest,mass-budget);num++;
 }while(split&&proof.peek()!=EOF);
 if(split)for(int a=0;a<n;a++)for(int b=0;b<n;b++){
    int i=min(a,n-1-a),j=min(b,n-1-b);
    need(cases[min(i,j)*n+max(i,j)]==1);
 }
 printf("PASS G%d excludes k=%d cases=%d min_gap=%lld\n",n,k,num,smallest);
}
