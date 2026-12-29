// C++17 with signed 128-bit integer arithmetic.
#include <cstdint>
#include <cstdlib>
#include <cmath>
#include <iostream>
#include <algorithm>
#include <array>
using namespace std;
using Z = __int128;
using I = int64_t;
constexpr I U = I(1)<<30, S = I(1)<<58, D = I(1)<<22;
using Row = array<int,4>;
constexpr Row A[]={{0,0,1,-1},{0,1,-1,0},{0,1,0,-1},{1,-1,-1,-1},{1,1,1,1}};
constexpr Row C[]={{0,0,1,-1},{0,1,-1,0},{0,1,0,-1},{1,-1,-1,-1},{1,0,0,1},{1,0,1,0},{1,1,0,0}};
constexpr Row CaseD[]={{0,0,1,-1},{0,1,-1,0},{1,-1,-1,-1},{1,-1,-1,1},{1,-1,1,1},{1,0,0,-1},{1,1,0,0},{1,1,1,1}};
Z sq(I x){return Z(x)*x;}
I root(Z n) {
    I r=I(sqrt(double(n)));
    while (sq(r)>n) --r;
    while (sq(r+1)<=n) ++r;
    return r;
}
struct Cell { I a,b,x,y; int u,v; };
I par,limit;
Cell make_cell(I a,I b,int u,int v){
    Z den=sq(U)+a*b;
    I x=I((sq(U)-a*b)*S/den);
    I y=I((Z(a+b)*U*(S/D)*par)/den);
    return {a,b,u*x,v*y,u,v};
}
I leaves,deep;
using Box = array<Cell,4>;
template<size_t N> void visit(const Row (&M)[N], Box &box, int depth=0){
    deep=max<I>(deep,depth);
    I X[N],Y[N],R[N];
    I sum=0;
    for(int j=0;j<int(N);j++){
        I x=0,y=0;
        for(int i=0;i<4;i++){ x+=box[i].x*M[j][i];y+=box[i].y*M[j][i]; }
        X[j]=x;Y[j]=y;
        R[j]=root(sq(x)+sq(y));
        sum+=R[j]+9;
    }
    if(sum<=limit){++leaves;return;}
    // Approximate derivatives only choose which interval to bisect.
    double gx[4]={},gy[4]={};
    for(int j=0;j<int(N);j++){
        double r=1./max<I>(1,R[j]);
        for(int i=0;i<4;i++){
            gx[i]+=M[j][i]*(X[j]*r);
            gy[i]+=M[j][i]*(Y[j]*r);
        }
    }
    double best=-1;
    int k=-1;
    for(int i=0;i<4;i++){
        auto [a,b,x,y,u,v]=box[i];
        if(b-a<2)continue;
        double l=double(a)/U,h=double(b)/U;
        double dx=gx[i]*u,dy=gy[i]*v*double(par)/D;
        double m=(l+h)*.5;
        double val=(h-l)*(h-l)*(abs(dx*(1-m*m)+2*m*dy)+1e-14)/(1+m*m);
        if(val>best){best=val;k=i;}
    }
    if(k<0){
        cerr<<"FAIL "<<par<<" excess "<<sum-limit<<"\n";
        for(auto c:box)cerr<<c.u<<" "<<c.v<<" "<<c.a<<" "<<c.b<<"\n";
        exit(1);
    }
    auto saved=box[k];auto [a,b,x,y,u,v]=saved;
    I mid=(a+b)/2;
    box[k]=make_cell(a,mid,u,v);visit(M,box,depth+1);
    box[k]=make_cell(mid,b,u,v);visit(M,box,depth+1);
    box[k]=saved;
}
template<size_t N> void verify(const Row (&M)[N], int bound){
    // S divided by (128 times D squared) equals 128, so the quadratic correction is exact.
    limit=bound*(root(sq(S)+sq(par*(S/D)))-I(sq(par*(S/D))/(128*Z(S))));
    leaves=deep=0;
    for(int signs=0;signs<128;signs+=2){
        Box box;
        for(int i=0;i<4;i++){
            box[i]=make_cell(0,U,(signs>>i&1)?-1:1,(signs>>(i+3)&1)&&i?-1:1);
        }
        visit(M,box);
    }
    cout<<"  "<<bound<<" "<<leaves<<" "<<deep<<flush;
}
int main(){
    for(int e=0;e<=20;e++){
        for(int m=4;m<=(e?7:4);m++){
            par=I(m)<<(20-e);
            cout<<e<<" "<<m<<flush;
            verify(A,6);verify(C,8);verify(CaseD,10);
            cout<<endl;
        }
    }
}
