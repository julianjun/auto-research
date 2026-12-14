// Exact native-coordinate per-image counts. Contiguous NCHW logits, packed uint8 labels.
// For every foreground class: intersection,pred,true,edges pred,true,P2,R2,P4,R4.
#include <cuda_runtime.h>
using u8=unsigned char;
using i64=long long;
constexpr int N=256, Max=6*9;
__device__ float mix(float a,float b,float t){return a+(b-a)*t;}
__global__ void classify(const float *z,const u8 *y,u8 *p,const i64 *meta,int *out,
                         int g,int patch,int c,int k,bool collapse){
    int b=blockIdx.y, j=threadIdx.x;
    meta+=b*7;
    i64 start=meta[0];
    int h=meta[1],w=meta[2],a=meta[3],d=meta[4],t=meta[5],l=meta[6];
    __shared__ int agg[Max];
    if(j<Max)agg[j]=0;
    __syncthreads();
    z+=b*c*g*g;
    for(int e=blockIdx.x*N+j;e<h*w;e+=gridDim.x*N){
        int target=y[start+e];
        if(target==255){p[start+e]=255;continue;}
        int r=e/w,s=e-r*w;
        float fy=((r+0.5f)*a/h+t)/patch-0.5f, fx=((s+0.5f)*d/w+l)/patch-0.5f;
        int y0=__float2int_rd(fy), x0=__float2int_rd(fx);
        float dy=fy-y0, dx=fx-x0;
        int y1=min(g-1,y0+1),x1=min(g-1,x0+1);
        y0=max(0,y0);x0=max(0,x0);
        float v[7],mx=-INFINITY;
        int cls=0;
        for(int q=0;q<c;q++){
            const float *f=z+q*g*g;
            float p0=mix(f[y0*g+x0],f[y0*g+x1],dx);
            float p1=mix(f[y1*g+x0],f[y1*g+x1],dx);
            v[q]=mix(p0,p1,dy);
            if(v[q]>mx){mx=v[q];cls=q;}
        }
        if(collapse)cls=(fmaxf(v[1],v[2])+log1pf(expf(-fabsf(v[1]-v[2])))>v[0]);
        p[start+e]=cls;
        if(cls)atomicAdd(agg+(cls-1)*9+1,1);
        if(target)atomicAdd(agg+(target-1)*9+2,1);
        if(cls&&cls==target)atomicAdd(agg+(cls-1)*9,1);
    }
    __syncthreads();
    if(j<k*9 && agg[j])atomicAdd(out+b*k*9+j,agg[j]);
}
__device__ bool diff(u8 v,u8 center){return v!=255 && v!=center;}
__device__ int edge(const u8 *f,int i,int r,int s,int h,int w){
    u8 v=f[i];
    if(!v||v==255)return 0;
    return ((s && diff(f[i-1],v))||(s+1<w && diff(f[i+1],v))||
            (r && diff(f[i-w],v))||(r+1<h && diff(f[i+w],v)))?v:0;
}
__global__ void edges(const u8 *y,const u8 *p,u8 *ey,u8 *ep,const i64 *meta){
    meta+=blockIdx.y*7;
    i64 start=meta[0];int h=meta[1],w=meta[2];
    for(int i=blockIdx.x*N+threadIdx.x;i<h*w;i+=gridDim.x*N){
        int r=i/w,s=i-r*w;
        ey[start+i]=edge(y+start,i,r,s,h,w);
        ep[start+i]=edge(p+start,i,r,s,h,w);
    }
}
__device__ void match(const u8 *f,int q,int *v,int r,int s,int h,int w,int offset){
    if(!q)return;
    v+=(q-1)*9+offset;
    atomicAdd(v+3,1);
    int best=17;
    for(int a=-4;a<=4;a++){
        if((unsigned)(r+a)>=(unsigned)h)continue;
        for(int b=-4;b<=4;b++){
            int dist=a*a+b*b;
            if(dist<best && (unsigned)(s+b)<(unsigned)w && f[(r+a)*w+s+b]==q)best=dist;
        }
        if(best<=4)break;
    }
    if(best<=4)atomicAdd(v+5,1);
    if(best<=16)atomicAdd(v+7,1);
}
__global__ void distances(const u8 *ey,const u8 *ep,const i64 *meta,int *out,int k){
    int j=threadIdx.x;
    meta+=blockIdx.y*7;
    i64 start=meta[0];int h=meta[1],w=meta[2];
    __shared__ int agg[Max];
    if(j<Max)agg[j]=0;
    __syncthreads();
    for(int i=blockIdx.x*N+j;i<h*w;i+=gridDim.x*N){
        int u=ep[start+i],v=ey[start+i];
        if(u||v){
            int r=i/w,s=i-r*w;
            match(ey+start,u,agg,r,s,h,w,0);
            match(ep+start,v,agg,r,s,h,w,1);
        }
    }
    __syncthreads();
    if(j<k*9 && agg[j])atomicAdd(out+blockIdx.y*k*9+j,agg[j]);
}
extern "C" int score(cudaStream_t stream,const float *z,const u8 *y,u8 *p,u8 *ey,u8 *ep,
                     const i64 *meta,int *out,int b,int g,int patch,int c,int k,int blocks,int full){
    dim3 grid(blocks,b);
    classify<<<grid,N,0,stream>>>(z,y,p,meta,out,g,patch,c,k,k==1&&c==3);
    if(full){
        edges<<<grid,N,0,stream>>>(y,p,ey,ep,meta);
        distances<<<grid,N,0,stream>>>(ey,ep,meta,out,k);
    }
    return cudaGetLastError();
}
