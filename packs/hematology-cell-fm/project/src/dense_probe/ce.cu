// Fused FP32 bilinear upsampling (align_corners=false) and mean cross entropy.
// Each CTA owns the pixels between four patch centers. Reduce gradients per warp.
#include <cuda_runtime.h>
__device__ float sum32(float x){
    for(int i=16;i>0;i/=2)x+=__shfl_down_sync(0xffffffff,x,i);
    return x;
}
template<int C>
__global__ void ce(const float *z,const unsigned char *y,const int *denom,float *grad,float *loss,
                   int g,int p){
    int i=threadIdx.x, a=blockIdx.y-1,b=blockIdx.x-1,n=g*p;
    int j=i/p,k=i-j*p;
    int r=a*p+p/2+j,s=b*p+p/2+k;
    float dy=(j+0.5f)/p, dx=(k+0.5f)/p;
    int target=(j<p && (unsigned)r<n && (unsigned)s<n)?y[(blockIdx.z*n+r)*n+s]:255;
    float divisor=1.f/float(*denom);
    int t=max(0,a)*g,d=min(a+1,g-1)*g,l=max(0,b),u=min(b+1,g-1);
    int idx[4]={t+l,t+u,d+l,d+u};
    float w[4]={(1-dy)*(1-dx),(1-dy)*dx,dy*(1-dx),dy*dx};
    float vals[C],mx=-INFINITY,correct=0.f;
    #pragma unroll
    for(int q=0;q<C;q++){
        int pos=(blockIdx.z*C+q)*g*g;
        float v=0.f;
        #pragma unroll
        for(int m=0;m<4;m++)v+=z[pos+idx[m]]*w[m];
        vals[q]=v;
        if(q==target)correct=v;
        mx=fmaxf(v,mx);
    }
    float norm=0;
    #pragma unroll
    for(int q=0;q<C;q++){vals[q]=expf(vals[q]-mx);norm+=vals[q];}
    float e=sum32(target==255?0.f:(mx-correct+logf(norm))*divisor);
    if((i&31)==0)loss[((blockIdx.z*gridDim.y+blockIdx.y)*gridDim.x+blockIdx.x)*8+i/32]=e;
    #pragma unroll
    for(int q=0;q<C;q++){
        int pos=(blockIdx.z*C+q)*g*g;
        float delta=target==255?0.f:(vals[q]/norm-float(target==q))*divisor;
        #pragma unroll
        for(int m=0;m<4;m++){
            float v=sum32(delta*w[m]);
            if((i&31)==0)atomicAdd(grad+pos+idx[m],v);
        }
    }
}
extern "C" int backward_ce(cudaStream_t stream,const float *z,const unsigned char *y,const int *denom,
                           float *grad,float *loss,int b,int c,int g,int patch){
    dim3 grid(g+1,g+1,b);
    if(c==2)ce<2><<<grid,256,0,stream>>>(z,y,denom,grad,loss,g,patch);
    else if(c==3)ce<3><<<grid,256,0,stream>>>(z,y,denom,grad,loss,g,patch);
    else if(c==6)ce<6><<<grid,256,0,stream>>>(z,y,denom,grad,loss,g,patch);
    else if(c==7)ce<7><<<grid,256,0,stream>>>(z,y,denom,grad,loss,g,patch);
    else return -1;
    return cudaGetLastError();
}
