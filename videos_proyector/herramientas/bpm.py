import subprocess,numpy as np,sys
for f in sys.argv[1:]:
    sr=11025; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4')
    h=256; n=len(x)//h; w=np.hanning(1024)
    S=np.array([np.abs(np.fft.rfft(x[i*h:i*h+1024]*w)) for i in range(n-4)]); L=np.log1p(20*S)
    o=np.maximum(0,np.diff(L,axis=0)).sum(1); o=o-np.convolve(o,np.ones(43)/43,'same'); fr=sr/h
    F=np.fft.rfft(o,2**18); fq=np.fft.rfftfreq(2**18,1/fr)*60; P=np.abs(F)
    best=max(np.arange(60,100,.02),key=lambda b:sum(P[np.argmin(abs(fq-b*k))] for k in (1,2,4)))
    e=[float(np.sqrt(np.mean(x[int(t*sr):int((t+4)*sr)]**2))) for t in np.arange(0,len(x)/sr-4,4)]
    ph=np.angle(F[np.argmin(abs(fq-best))]); print(f,'bpm',round(best,2),'fase s',round((-ph/(2*np.pi)%1)*60/best,3)); print(' rms/4s',[round(v,2) for v in e])
