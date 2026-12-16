from PIL import Image,ImageDraw,ImageFont
import math, functools
from pathlib import Path
S=2
ink='#172F46'; dark='#204761'; teal='#007F78'; peach='#F6B66F'; red='#C44F32'; sky='#E1EFF6'; mist='#DFF3EC'; pale='#FCF2DD'; blue='#356BA6'; mute='#50677B'; white='#FFFFFF'
@functools.lru_cache(None)
def font(size,bold):
    return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',round(size*S))
def pt(xy):return tuple(round(t*S) for t in xy)
def label(x,y,t,size=19,c=ink,b=False,a='mm'):
    f=font(size,b)
    l,u,r,v=draw.textbbox(pt((x,y)),str(t),font=f,anchor=a)
    assert l>=0 and r<=im.width and v<=im.height and u>=0,(t,l,u,r,v)
    draw.text(pt((x,y)),str(t),font=f,fill=c,anchor=a)
def poly(v,f,stroke=ink,w=2):
    draw.polygon([pt(t) for t in v],fill=f)
    if stroke: line([*v,v[0]],stroke,w)
def line(v,c=ink,w=2):
    draw.line([pt(t) for t in v],fill=c,width=round(w*S),joint='curve')
def circ(x,y,r=5,c=teal,stroke=None):
    draw.ellipse(pt((x-r,y-r,x+r,y+r)),fill=c,outline=stroke,width=2*S)
def rect(x,y,x1,y1,c,stroke=None,r=12):
    draw.rounded_rectangle(pt((x,y,x1,y1)),radius=S*r,fill=c,outline=stroke,width=2*S)
def dash(a,b,c=teal,w=2,d=8):
    l=math.dist(a,b)
    def p(t):return tuple(x+(y-x)*min(t/l,1) for x,y in zip(a,b))
    for j in range(0,int(l),int(d*1.8)):line([p(j),p(j+d)],c,w)
def arrow(a,b,c=red,w=2.6,curve=0):
    dx,dy=b[0]-a[0],b[1]-a[1]
    l=math.hypot(dx,dy)
    v=[(a[0]+t*dx+curve*4*t*(1-t)*dy/l,a[1]+t*dy-curve*4*t*(1-t)*dx/l) for t in [j/40 for j in range(41)]]
    line(v,c,w)
    th=math.atan2(b[1]-v[-3][1],b[0]-v[-3][0])
    poly([b]+[(b[0]-14*math.cos(th+h),b[1]-14*math.sin(th+h)) for h in [.45,-.45]],c,None)
def start(code,title,sub,w=1000,h=460):
    global im,draw
    im=Image.new('RGB',(w*S,h*S),'#F8FAFB')
    draw=ImageDraw.Draw(im)
    rect(24,18,103,55,ink,r=8)
    label(63,36,code,18,white,True)
    label(122,36,title,26,ink,True,'lm')
    label(w-25,37,sub,16,mute,False,'rm')
def row(titles,subs,h=460,w=1000):
    a=(w-32)/len(titles)
    for i,(t,u) in enumerate(zip(titles,subs)):
        x=16+a*i
        rect(x+6,74,x+a-6,h-16,white,'#E2EAF0',14)
        label(x+a/2,104,t,20,teal,True)
        label(x+a/2,h-45,u,17,mute)
    return [16+a*(i+.5) for i in range(len(titles))]
def save(name):
    im.save(dest/(name+'.png'),optimize=True)
def kite():
    start('F 01','先固定底角，再把两条边送到中线','虚线为折痕   ·   橙色为纸的背面',h=478)
    centers=row(['1   左右角重合后展开','2   右下边贴中线','3   左下边也贴中线'],['对齐 B 和 D，保留竖痕','捏住 A，让 B 落到 F','两条纸边在中线相遇'],478)
    for k,x in enumerate(centers):
        y=272;r=119;h=r*(2-math.sqrt(2));j=r-h
        A=(x,y+r);B=(x+r,y);D=(x-r,y);C=(x,y-r);E=(x+h,y-j);G=(x-h,y-j);F=(x,y-j)
        poly([A,B,C,D],sky if k==0 else '#F3F6F8',ink if k==0 else '#D4DFE5')
        if k==0:
            dash(A,C)
            arrow((x+109,y),(x-109,y),red,2.5,-28)
            label(x-136,y,'D',17);label(x+135,y,'B',17)
        if k==1:
            poly([A,E,C,D],sky)
            poly([A,E,F],peach)
            dash(C,F)
            dash(A,E,teal)
            arrow((x+114,y-1),(x+4,F[1]-2),red,2.6,-19)
            label(x+133,y,'B',17);label(x-13,F[1]-10,'F',16,red,True)
            label(E[0]+13,E[1]+10,'E',16)
        if k==2:
            poly([A,E,C,G],sky)
            poly([A,E,F],peach)
            poly([A,G,F],peach)
            line([C,F],mute,1.5)
            arrow((x-114,y),(x-4,F[1]-2),red,2.6,19)
            label(x+11,F[1]-13,'F',16,red,True);label(E[0]+13,E[1],'E',16)
        label(x,A[1]+16,'A',16);label(x,C[1]-16,'C',16)
    save('折01-风筝三步')
    start('F 01','展开右侧，看见两个等长关系','正方形边长记为 a',h=468)
    x=256;y=263;r=168;h=r*(2-math.sqrt(2));j=r-h
    A=(x,y+r);B=(x+r,y);D=(x-r,y);C=(x,y-r);E=(x+h,y-j);F=(x,y-j)
    poly([A,B,C,D],white)
    poly([A,E,B],pale)
    poly([A,E,F],mist)
    line([C,F],teal,4);line([F,E],teal,4);line([E,B],teal,4)
    line([(x,F[1]-14),(x+14,F[1]-14),(x+14,F[1])],teal,2)
    dash(A,E,red)
    for p,q in [(C,F),(F,E),(E,B)]:
        u,v=(p[0]+q[0])/2,(p[1]+q[1])/2
        dx=(p[1]-q[1])/12;dy=(q[0]-p[0])/12
        line([(u-dx,v-dy),(u+dx,v+dy)],ink,2.5)
    for t,p,u,v in [('A',A,0,17),('B',B,20,0),('C',C,0,-15),('D',D,-20,0),('E',E,16,-9),('F',F,-16,0)]:
        circ(*p,4,ink);label(p[0]+u,p[1]+v,t,18,ink,True)
    for i,(a,b) in enumerate([('折叠把 B 送到 F','折痕上的 A、E 不动，所以 AF = AB，EF = EB。'),('观察三角形 EFC','F 处是直角，C 处是 45°，因此 CF = EF。'),('沿对角线做减法','BE = CF = AC − AF = (√2 − 1) a。')]):
        label(509,119+i*108,a,20,teal,True,'lm');label(509,158+i*108,b,17,ink,False,'lm')
    save('折01-量一量')
def bookmark():
    start('F 02','用一个口袋夹住书角','A 是双层的顶点   ·   每格延续上一格',w=1000,h=686)
    for k in range(6):
        x=180+k%3*320;y=224+300*(k//3);r=128
        rect(x-154,y-146,x+154,y+135,white,'#E2EAF0')
        label(x,y-120,['1   折成双层三角形','2   两个底角向上试折','3   展开两角，压下前层','4   沿旧痕合回两角','5   把两只尖角塞进去','6   旋转后套在书页上'][k],18,teal,True)
        A=(x,y-79);B=(x+r,y+49);C=(x-r,y+49);M=(x,y+49);L=(x-64,y-15);R=(x+64,y-15)
        if k<=2:
            poly([A,B,C],sky)
            if k==0:
                label(x,y-91,'A',15);label(x-r,y+64,'C',15);label(x+r,y+64,'B',15)
            if k==1:
                dash(M,L);dash(M,R);arrow((x-120,y+41),(x-6,y-75),red,2.4,39);arrow((x+120,y+41),(x+6,y-75),red,2.4,-39)
            if k==2:
                poly([L,M,R],peach);dash(L,R)
                arrow((x+3,y-72),(x+4,y+43),red,2.6,23)
        if k in (3,4):
            poly([A,R,M,L],sky)
            poly([L,M,R],peach)
            if k==3:
                poly([L,A,M],mist);poly([R,A,M],mist)
                dash(L,R,teal)
            else:
                poly([L,(x-5,y-55),(x-5,y-15)],mist)
                poly([R,(x+5,y-55),(x+5,y-15)],mist)
                for m in [-1,1]:arrow((x+m*12,y-49),(x+m*10,y+8),red,2.5,10*m)
        if k==5:
            rect(x-101,y-65,x+77,y+69,sky,ink,2)
            for j in range(4):line([(x-78,y-26+j*23),(x+30,y-26+j*23)],'#8FAABE',2)
            poly([(x-14,y-65),(x+77,y-65),(x+77,y+26)],peach)
        label(x,y+105,['长边在下，顶角朝上','使 B、C 分别与 A 重合','仅折一层到长边中点','两层尖角仍能单独掀起','沿水平口向下翻入夹层','轻晃书页也不会掉'][k],16,mute)
    save('折02-书角')
def base():
    start('F 03','同一组折痕，换一面收拢','实线为纸边   ·   虚线为预折',h=450)
    centers=row(['1   先折两条对角线','2   翻面再折两条中线','3   从两侧向中心推'],['每次对折后都展开','让正反两组折痕方向相反','四角聚拢成小方形，压平'],450)
    for k,x in enumerate(centers):
        y=261;r=99
        if k<2:
            poly([(x-r,y-r),(x+r,y-r),(x+r,y+r),(x-r,y+r)],sky if k==0 else pale)
            for i in [-1,1]:dash((x-i*r,y-r),(x+i*r,y+r),teal if k==0 else mute,2)
            if k==1:
                dash((x-r,y),(x+r,y),red);dash((x,y-r),(x,y+r),red)
        else:
            poly([(x-93,y),(x,y-103),(x+93,y),(x,y+103)],sky)
            poly([(x-93,y),(x-28,y+5),(x,y+103)],peach)
            poly([(x+93,y),(x+28,y+5),(x,y+103)],peach)
            line([(x-28,y+5),(x,y-103),(x+28,y+5)],ink)
            arrow((x-134,y),(x-58,y));arrow((x+134,y),(x+58,y))
    save('折03-双正方形')
def maps():
    start('M 01','左逆要把每个起点送回原处','同一对集合   ·   从左向右读',h=452)
    centers=row(['1   先看 f','2   再构造 g','3   检查复合'],['p 和 q 各有唯一来处','r 没被用到，这里选 1','两条路径都回到起点'],452)
    for k,x in enumerate(centers):
        if k==2:
            for i,l in enumerate([('1','p','1'),('2','q','2')]):
                y=212+i*102
                for j,t in enumerate(l):
                    u=x+(j-1)*102
                    circ(u,y,22,mist if j!=1 else sky)
                    label(u,y,t,20,ink,True)
                for j,c in enumerate((teal,blue)):
                    u=x+(j-1)*102
                    arrow((u+25,y),(u+77,y),c);label(u+51,y-19,'fg'[j],16,c,True)
            for j,t in enumerate('ABA'):label(x+(j-1)*102,149,t,18,mute,True)
            continue
        for j,(t,ls,cl) in enumerate([('A','12',mist),('B','pqr',sky)][::1 if k==0 else -1]):
            u=x+(j*2-1)*86
            label(u,149,t,18,mute,True)
            rect(u-36,173,u+36,371,cl,r=32)
            for i,z in enumerate(ls):
                v=206+i*65
                circ(u,v,19,white);label(u,v,z,19,red if z=='r' else ink,True)
        for i in range(2):
            v=206+i*65;arrow((x-62,v),(x+62,v),teal if k==0 else blue)
        if k==1:arrow((x-62,336),(x+62,212),red,2.4,-23)
    save('数01-左逆')
    start('M 02','一个值有两个原像，右逆可以选其一','实线为选中的路径   ·   橙虚线为另一选择',h=427)
    centers=row(['1   满射 h','2   选一个截面 s','3   复合有方向'],['1 和 2 的像相同','p 选 1 或者 2 都可以','从 2 出发却回到了 1'],427)
    for j,x in enumerate(centers):
        if j==2:
            for i,t in enumerate(['p → 1 → p','q → 3 → q','2 → p → 1']):
                label(x,175+70*i,t,24,teal if i!=2 else red,True)
            continue
        for i in range(3):
            u=x+(-88 if j==0 else 88);v=172+75*i
            circ(u,v,22,mist);label(u,v,i+1,20)
        for i,t in enumerate('pq'):
            u=x+(88 if j==0 else -88);v=210+93*i
            circ(u,v,22,sky);label(u,v,t,20)
        for i in range(3):
            v=172+75*i;z=210 if i<2 else 303
            if j==0:arrow((x-62,v),(x+62,z),teal)
            elif i==1:dash((x-62,z),(x+62,v),red)
            else:arrow((x-62,z),(x+62,v),blue)
    save('数02-右逆')
def more():
    start('M 04','从整数到三个余数类','每一行是一条纤维   ·   同色的数归入同一类',h=412)
    for i,(c,bg) in enumerate([(teal,mist),(blue,sky),(red,pale)]):
        y=130+93*i
        rect(40,y-34,675,y+34,bg)
        for j,t in enumerate(['…']+[str(3*n+i) for n in range(-2,3)]+['…']):label(85+90*j,y,t,22,c,True)
        arrow((704,y),(802,y),c)
        label(882,y,f'[ {i} ]',26,c,True)
    save('数04-余数类')
    start('M 05','旋转正方形，看见四阶循环群','每一步都逆时针转 90°',h=364)
    for k in range(4):
        x=133+k*244;y=197
        v=[(x-64,y-64),(x+64,y-64),(x+64,y+64),(x-64,y+64)]
        poly(v,sky)
        for j in range(4):
            a,b=v[(j-k)%4]
            circ(a,b,16,red if j==0 else teal)
            label(a,b,'ABCD'[j],16,white,True)
        if k<3:arrow((x+89,y),(x+155,y),teal)
        label(x,314,['0°','90°','180°','270°'][k],20,ink,True)
    save('数05-旋转')
    start('M 17','开集是指定的子集，不靠距离判断','在三个点上试验开集公理',h=356)
    for i,x in enumerate([130,376,622,868]):
        rect(x-107,109,x+107,260,white,'#CCDCE3')
        if i:rect(x-95,151,x-95+63*i,220,mist,teal,r=30)
        for j,l in enumerate('abc'):
            circ(x-63+63*j,185,5,ink);label(x-63+63*j,132,l,16)
        label(x,302,['空集','{a}','{a, b}','{a, b, c}'][i],21,teal,True)
    save('数17-开集')
    start('M 23','两个余有限开集为什么必定相交','只画出无限集合中的一小段',h=393)
    for i,s in enumerate([{2,6},{4,6},{2,4,6}]):
        y=120+i*87
        label(102,y,['U','V','U ∩ V'][i],21,ink,True)
        for j in range(10):
            x=207+j*75
            if j in s:circ(x,y,13,white,red);line([(x-9,y+9),(x+9,y-9)],red,2)
            else:circ(x,y,12,teal if i==2 else blue)
        label(951,y,'…',23,mute)
    label(508,359,'每行只删去有限多个点，合并两份删除清单仍然有限。',17,mute)
    save('数23-余有限')
    start('M 25','方程同时成立，还是至少一个成立','只画实点   ·   代数计算可在复数上做',h=444)
    centers=row(['1   两个方程同时成立','2   两个因子至少一个为零','3   把 y 换成 x 的平方'],['V(x, y)  只有原点','V(xy)  两条坐标轴','V(y − x²)  一条抛物线'],444)
    for k,x in enumerate(centers):
        y=262 if k<2 else 335
        for a,b in [((x-113,y),(x+113,y)),((x,365),(x,144))]:arrow(a,b,'#9BAFBD',1.8)
        if k==0:circ(x,y,8,red)
        if k==1:line([(x-103,y),(x+103,y)],teal,5);line([(x,y-101),(x,y+94)],blue,5)
        if k==2:line([(x+i,y-.017*i*i) for i in range(-102,103)],teal,4)
    save('数25-零点集')
    start('M 31','点往前走，函数往回拉','沿实点示意   ·   代数式在复数域也成立',h=396)
    for x,t,s in [(164,'直线','t = 2'),(836,'抛物线','(2, 4)')]:
        rect(x-126,94,x+126,347,mist if x==164 else sky)
        label(x,133,t,22,ink,True);label(x,186,s,22)
        label(x,280,'t + t²' if x==164 else 'x + y',24,teal,True)
        label(x,315,'取值为 6',16,mute)
    arrow((320,185),(680,185),blue,3);label(500,149,'代入参数  t → (t, t²)',20,blue,True)
    arrow((680,280),(320,280),teal,3);label(500,245,'与参数映射复合',20,teal,True)
    save('数31-拉回')
def build(path):
    global dest
    dest=path
    dest.mkdir(parents=True,exist_ok=True)
    kite();bookmark();base();maps();more()
if __name__=='__main__': build(Path('从折纸到代数几何/图解'))
