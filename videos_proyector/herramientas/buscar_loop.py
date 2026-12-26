import subprocess,sys,numpy as np
for src in sys.argv[1:]:
    sr=8000; m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4'); h=200; w=np.hanning(1024)
    A=np.array([np.log1p(10*np.abs(np.fft.rfft(m[i:i+1024]*w))[:350]) for i in range(0,len(m)-1024,h)]); A-=A.mean(0); A/=np.linalg.norm(A,axis=1,keepdims=True)+1e-9; fr=sr/h; r=[]
    for d in range(int(60*fr),int(95*fr)):
        c=(A[:-d]*A[d:]).sum(1); k=int(4*fr); q=np.convolve(c,np.ones(k)/k,'valid')
        lo=int(3*fr); 
        if len(q)>lo: i=lo+int(q[lo:].argmax()); r.append((round(float(q[i]),3),d/fr,i/fr))
    r.sort(reverse=True); seen=[]
    for a in r:
        if all(abs(a[1]-b[1])>.5 for b in seen): seen.append(a)
        if len(seen)==7: break
    print(src,seen)
