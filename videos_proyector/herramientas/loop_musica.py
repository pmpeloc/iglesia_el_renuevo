"""Corta un tema en un loop exacto: largo en compases enteros y la cola fundida sobre el comienzo."""
import subprocess,sys,numpy as np
src,out,bpm,bars,D,lo=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]); sr=48000
tempo=bars*240/bpm/D
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-af',f'atempo={tempo:.6f}','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2)
n=round(D*sr); beat=D/bars/4; X=round(beat*sr/2)
m=x.mean(1)[::6]; h=400; w=np.hanning(2048); fr=sr/6/h
A=np.array([np.log1p(10*np.abs(np.fft.rfft(m[i:i+2048]*w))[:600]) for i in range(0,len(m)-2048,h)]); A-=A.mean(0)
k=int(4*fr); d=round(D*fr); best=(-9,0)
for s in range(int(lo*fr),len(A)-d-k-1):
    a,b=A[s:s+k],A[s+d:s+d+k]; c=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()); best=max(best,(c,s))
s=int(best[1]*h*6); print('parecido en la costura %.3f'%best[0],'desde %.2f s'%(s/sr),'tempo x%.4f'%tempo)
y=x[s:s+n].copy(); f=np.linspace(0,np.pi/2,X)[:,None]; y[:X]=y[:X]*np.sin(f)**2+x[s+n:s+n+X]*np.cos(f)**2
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-af',f'volume={sys.argv[7]}dB','-c:a','pcm_s16le',out],input=y.astype('f4').tobytes(),check=True)
