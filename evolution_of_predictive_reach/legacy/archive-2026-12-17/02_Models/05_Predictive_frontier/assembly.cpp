// C++17. Discrete-time population and work-account simulation.
// Build with c++ -O3 -std=c++17 assembly.cpp -o assembly
// Run with ./assembly mode seed [T=1200] [V=500] [steps=40] [S=620] [B=15.5]
//          [cap=20] [mu=default] [r=1] [observer_mu=0.002] [switch=0.001] [eta=0.00015] [lambda=0.0005].
// A colony is an emitter/receiver pair, not an organism with free extra memory.
// Work unit of account = 1/4 structural unit. All energy accounts are integers.
#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
#include <string>
#include <random>
#include <stdexcept>
#include <algorithm>
#include <numeric>
using namespace std;
using I=long long;

struct Node {
    I count=0, wallet=0;
    int price=0;                 // tickets for a new assembly
    vector<pair<int,double>> routes;
};
struct Simulator {
    string mode;
    int T,V,steps,N,M,sz;
    double S,B,s,mu,r,nu,switching;
    bool independent,parasites,building,parts;
    double eta,loss;
    vector<I> reserve,moveup,movedown;
    I up=0,down=0;
    mt19937_64 rng;
    vector<Node> h,p;
    vector<double> dep,threat,hit;
    vector<I> hn;
    vector<int> live;
    I input=0, captured=0, waste=0, natural=0, transferred=0, start=0;
    I pool=0; // cumulative input through previous tick
    double beta=1, dt;
    int idx(int n,int j) const {return 1+n*M+j;}
    int low(int i) const {return max(i-1,0);}
    int high(int i) const {return min(i+1,N);}
    I bin(I n, double q) {
        if(n==0||q<=0) return 0;
        if(q>=1) return n;
        return binomial_distribution<I>(n,q)(rng);
    }
    void route(Node& a,int j,double prob) {
        if(prob>0) a.routes.emplace_back(j,prob);
    }
    // Split captured work before building. Mutation is symmetric in work
    // shares. All parents making the same offspring type pool their tickets.
    void invest(vector<Node>& nodes,int cur,I a) {
        if(!a) return;
        double left=1;
        for(auto [j,prob]:nodes[cur].routes){
            I d=bin(a,prob/left);
            nodes[j].wallet+=d; a-=d; left-=prob;
        }
        nodes[cur].wallet+=a;
    }
    I stock() const{
        I b=accumulate(reserve.begin(),reserve.end(),0LL);
        for(const auto* group:{&h,&p}) for(const auto& c:*group)
            b+=c.count*c.price+c.wallet;
        return b;
    }
    void construct(vector<Node>& group){
        for(auto& a:group) if(a.wallet>=a.price){
            a.count+=a.wallet/a.price;
            a.wallet%=a.price;
        }
    }
    Simulator(int argc,char** argv):mode(argv[1]),rng(stoull(argv[2])){
        T=argc>3?stoi(argv[3]):1200;
        V=argc>4?stoi(argv[4]):500;
        steps=argc>5?stoi(argv[5]):40;
        S=argc>6?stod(argv[6]):620;
        B=argc>7?stod(argv[7]):15.5;
        N=argc>8?stoi(argv[8]):20;
        independent=mode=="split";
        mu=argc>9?stod(argv[9]):(independent?.008:.001);
        r=argc>10?stod(argv[10]):1.;
        nu=argc>11?stod(argv[11]):.002;
        switching=argc>12?stod(argv[12]):.001;
        parts=(mode=="parts"||mode=="parts_alone"||mode=="parts_blind"||mode=="parts_exposed"||mode=="parts_general"||mode=="parts_origin");
        building=parts||mode=="build"||mode=="build_alone";
        eta=argc>13?stod(argv[13]):.00015;
        loss=argc>14?stod(argv[14]):.0005;
        if(building) mu=0;
        if(eta<0||eta>1||loss<0||loss>1) throw runtime_error("invalid building parameter");
        vector<string> valid={"paired","split","blind","exposed","no_observer","no_bonus","founders","fixed_observer","partial","build","build_alone","parts","parts_alone","parts_blind","parts_exposed","parts_general","parts_origin"};
        if(find(valid.begin(),valid.end(),mode)==valid.end()) throw runtime_error("unknown mode");
        if(mode=="fixed_observer")nu=0;
        if(mode=="no_bonus") B=2;
        if((parts&&steps<3)||N<0||N>64||V<=0||T<1||steps<=0||B<2||mu<0||mu>.24||switching<0||switching>.04||nu<0||nu>.5||r<0||r>1||S<=0)
            throw runtime_error("invalid parameter");
        M=N+1;sz=1+M*M;s=2/B;dt=1./steps;
        parasites=mode!="no_observer" && mode!="build_alone" && mode!="parts_alone";
        reserve.resize(parts?2*sz:M);moveup.resize(M);movedown.resize(M);
        h.resize(sz);p.resize(M);dep.resize(sz);hit.resize(M*M);hn.resize(M);threat.resize(M);
        h[0].price=8;route(h[0],idx(0,0),switching);
        for(int n=0;n<M;n++){
            p[n].price=4*(2+n);
            route(p[n],low(n),nu);route(p[n],high(n),nu);
            for(int j=0;j<M;j++){
                int i=idx(n,j);h[i].price=8+2*(n+j);
                route(h[i],0,switching);
                if(independent){
                    // One change per mutated ticket. Both signs equally likely.
                    route(h[i],idx(low(n),j),mu);route(h[i],idx(high(n),j),mu);
                    route(h[i],idx(n,low(j)),mu);route(h[i],idx(n,high(j)),mu);
                }else{
                    route(h[i],idx(low(n),low(j)),mu);route(h[i],idx(high(n),high(j)),mu);
                }
                dep[i]=((mode=="blind"||mode=="parts_blind")?exp2(-n):exp2(-max(n-j,0)));
                double a=exp2(-max(n-j,0));   // observer j against n
                if(mode=="exposed"||mode=="parts_exposed") a=1.;
                if(mode=="partial") a=.08+.92*a;
                hit[n*M+j]=a;
            }
        }
        // Equilibrate the n=0 community, with at least one solitary founder.
        double P=min(B,S/5.), co=min(4.,max(S/2-1,0.));
        h[0].count=max(1LL,llround(V*(S/B-1-co)));
        h[idx(0,0)].count=max(1LL,llround(V*co));
        p[0].count=parasites?max(1LL,llround(V*max(0.,P-2))):0;
        if(mode=="founders"){h[0].count=V;h[idx(0,0)].count=V;p[0].count=V;}
        if(building && mode!="parts_origin"){
            if(N<1||h[1].count<3*V) throw runtime_error("founder transfer not feasible");
            // Replace three 0-bit founders by two 1-bit founders at equal cost.
            h[1].count-=3*V;h[idx(1,1)].count+=2*V;
        }
        start=stock();
    }
    I count_living(){
        I xt=h[0].count;
        live.clear();fill(hn.begin(),hn.end(),0);
        for(int i=1;i<sz;i++) if(h[i].count>0){
            xt+=h[i].count; hn[(i-1)/M]+=h[i].count;live.push_back(i);
        }
        return xt;
    }
    double align(int i,I xt) const{
        if(i==0)return 0;
        return dep[i]*(r+(1-r)*double(hn[(i-1)/M])/max(1LL,xt));
    }
    void report(int t,I xt){
        I x0=h[0].count,y=0,eligible=0;double num=0,match=0,co_mean=0;
        vector<I> hist(M,0),matchpop(M,0);
        for(int i:live){
            int n=(i-1)/M,j=(i-1)%M,q=(mode=="blind"||mode=="parts_blind")?0:min(n,j);
            num+=q*h[i].count; match+=h[i].count*align(i,xt);
            hist[q]+=h[i].count; if(n==j) matchpop[n]+=h[i].count;
            eligible+=h[i].count;
        }
        co_mean=num/max(1LL,eligible);
        int front=0,occupied=0,kf=0;
        for(int n=0;n<M;n++){
            if(hist[n]>=V*.5){front=n;occupied++;}
            y+=p[n].count;if(p[n].count>=V*.5)kf=n;
        }
        I bal=start+captured-natural-waste-stock();
        if(bal||captured>input) throw runtime_error("stock mismatch");
        double expected=S*(s*xt+(1-s)*match)/(V+xt);
        cout<<t<<','<<front<<','<<kf<<','<<num/max(1LL,xt)<<','<<co_mean<<','<<double(x0)/V<<','<<double(xt-x0)/V<<','<<double(y)/V<<','<<expected*.125<<','<<double(matchpop[0])/V<<','<<occupied<<','<<input<<','<<captured<<','<<natural<<','<<transferred<<','<<waste<<','<<stock()<<','<<bal<<','<<up<<','<<down;
        for(int i=0;i<M;i++) cout<<','<<double(hist[i])/V;
        cout<<'\n';
    }
    void run(){
        cout<<setprecision(11);
        cout<<"time,front,observer_front,mean_q,pair_q,solitary,pairs,observers,expected_load,zero_pairs,classes,input,captured,natural,transfer,heat,stock,balance,up,down";
        for(int i=0;i<M;i++)cout<<",x"<<i;
        cout<<'\n';
        for(I t=0;t<=I(T)*steps;t++){
            I xt=count_living();
            if(t%steps==0) report(t/steps,xt);
            if(t==I(T)*steps)break;
            // Multinomial allocation of the released budget to hosts or bypass.
            input=llround(4*S*V*(t+1)/steps);
            I a=input-pool;pool=input;
            double den=double(V+xt);
            auto award=[&](int i){
                double d=h[i].count*(s+(1-s)*align(i,xt));
                I z=bin(a,d/den);den-=d;a-=z;captured+=z;
                if(building && i>0){
                    int n=(i-1)/M;
                    // Under the same draw an informed receiver succeeds and a
                    // blind guess fails with conditional probability extra.
                    // The primary rule uses only that increment.
                    // The general-funding controls instead draw on all
                    // paired work, calibrated at n=j=6, B=15.5.
                    if(parts && z>0){
                        int j=(i-1)%M;
                        int q=(mode=="parts_blind")?0:min(n,j);
                        double extra=(1-s)*align(i,xt)*(1-exp2(-q))/(s+(1-s)*align(i,xt));
                        if(mode=="parts_general"||mode=="parts_origin")
                            extra=(13.5/15.5)*(63./64.);
                        I paid=bin(z,eta*extra), emit=bin(paid,.5);
                        // A blocked choice at the cap goes to ordinary births.
                        if(n<N){reserve[2*i]+=emit;z-=emit;}
                        if(j<N){reserve[2*i+1]+=paid-emit;z-=paid-emit;}
                    } else if(n>0 && n<N && z>0){
                        double extra=(1-s)*align(i,xt)*(1-exp2(-n))/(s+(1-s)*align(i,xt));
                        I paid=bin(z,eta*extra);
                        z-=paid;reserve[n]+=paid;
                    }
                }
                invest(h,i,z);
            };
            if(h[0].count)award(0);
            for(int i:live)award(i);
            // Simultaneous deaths. Each capture kills one host and gives
            // exactly half its structural work to the successful observer.
            for(int n=0;n<M;n++) if(hn[n]){
                double L=0; for(int k=0;k<M;k++)L+=hit[n*M+k]*p[k].count;
                threat[n]=L;
            }
            I d0=bin(h[0].count,dt);natural+=8*d0; h[0].count-=d0;
            for(int i:live){
                int n=(i-1)/M;
                int cost=h[i].price;
                double L=threat[n],rate=1+beta*L*4/(V*cost);
                if(dt*rate>.999) throw runtime_error("increase steps per unit time");
                I dead=bin(h[i].count,dt*rate),normal=bin(dead,1/rate),att=dead-normal;
                h[i].count-=dead;natural+=normal*cost;transferred+=att*(cost/2);waste+=att*(cost/2);
                for(int k=0;k<M&&att;k++) if(p[k].count){
                    double wt=hit[n*M+k]*p[k].count;
                    I hits=wt>=L-1e-7?att:bin(att,wt/L);
                    invest(p,k,hits*(cost/2));L-=wt;att-=hits;
                }
                if(att)throw runtime_error("unassigned capture");
            }
            for(auto& a:p) if(a.count){
                I d=bin(a.count,dt);a.count-=d;natural+=d*a.price;
            }
            if(parts){
                // Use simultaneous moves. No individual can change two parts
                // in a tick. Both dimensions can be lost or gained.
                vector<I> change(sz,0);
                for(int i:live){
                    int n=(i-1)/M,j=(i-1)%M;
                    I a=h[i].count;
                    I de=n?bin(a,dt*loss):0;
                    I dr=j?bin(a-de,dt*loss/(1-(n?dt*loss:0))):0;
                    a-=de+dr;
                    if(de)change[idx(n-1,j)]+=de;
                    if(dr)change[idx(n,j-1)]+=dr;
                    down+=de+dr;natural+=2*(de+dr);
                    I e=reserve[2*i]/2,b=reserve[2*i+1]/2;
                    if(e+b>a){
                        // Draw without replacement if two queues compete
                        // for the last few eligible assemblies of a type.
                        I c=0;
                        for(I z=0;z<a;++z)c+=bin(1,double(e-c)/(e+b-z));
                        e=c;b=a-c;
                    }
                    if(e)change[idx(n+1,j)]+=e;
                    if(b)change[idx(n,j+1)]+=b;
                    reserve[2*i]-=2*e;reserve[2*i+1]-=2*b;
                    change[i]-=de+dr+e+b;up+=e+b;
                }
                for(int i=1;i<sz;++i)h[i].count+=change[i];
            }else if(building){
                for(int n=1;n<M;++n){
                    I live_n=h[idx(n,n)].count;
                    movedown[n]=bin(live_n,dt*loss);
                    moveup[n]=min(live_n-movedown[n],reserve[n]/4);
                    reserve[n]-=4*moveup[n];
                }
                for(int n=1;n<M;++n){
                    h[idx(n,n)].count-=movedown[n]+moveup[n];
                    h[idx(n-1,n-1)].count+=movedown[n];
                    if(n<N)h[idx(n+1,n+1)].count+=moveup[n];
                    natural+=4*movedown[n];up+=moveup[n];down+=movedown[n];
                }
            }
            construct(h);construct(p);
        }
    }
};
int main(int argc,char** argv){
    if(argc<3){cerr<<"usage: assembly mode seed [T V steps S B cap mu r nu switch eta lambda]\n";return 1;}
    try{Simulator(argc,argv).run();} catch(const exception& e){cerr<<e.what()<<'\n';return 2;}
}
