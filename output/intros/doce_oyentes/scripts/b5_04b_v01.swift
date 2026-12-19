// Motion graphics for B5. Run through b5_04b_v01.sh.
import AppKit
let photo = NSImage(contentsOfFile:"arte/C-CINE/01B-Cristian-44-B2-frente-tres-cuartos-perfil-v01.png")!
func color(_ v:Int,_ a:CGFloat=1)->NSColor {NSColor(srgbRed:CGFloat(v>>16)/255,green:CGFloat((v>>8)&255)/255,blue:CGFloat(v&255)/255,alpha:a)}
let ink=color(0x24312d),paper=color(0xead6a7),rust=color(0xa1321e),black=color(0x0b1212)
let frame=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:1920,pixelsHigh:1080,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
let ctx=NSGraphicsContext(bitmapImageRep:frame)!,g=ctx.cgContext
NSGraphicsContext.current=ctx
func rect(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ col:NSColor,_ r:CGFloat=0){
 col.setFill();NSBezierPath(roundedRect:NSRect(x:x,y:y,width:w,height:h),xRadius:r,yRadius:r).fill()
}
func stroke(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ col:NSColor,_ lw:CGFloat,_ r:CGFloat=0){
 col.setStroke();let p=NSBezierPath(roundedRect:NSRect(x:x,y:y,width:w,height:h),xRadius:r,yRadius:r);p.lineWidth=lw;p.stroke()
}
func grad(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ colors:[Int],_ angle:CGFloat=0){
 NSGradient(colors:colors.map{color($0)})!.draw(in:NSRect(x:x,y:y,width:w,height:h),angle:angle)
}
func txt(_ s:String,_ x:CGFloat,_ y:CGFloat,_ size:CGFloat,_ col:NSColor=ink,_ face:String="DINCondensed-Bold",_ center:Bool=false){
 let attr:[NSAttributedString.Key:Any]=[.font:NSFont(name:face,size:size)!,.foregroundColor:col]
 s.draw(at:NSPoint(x:x-(center ? s.size(withAttributes:attr).width/2:0),y:y),withAttributes:attr)
}
func shadow(_ d:CGFloat,_ b:CGFloat){g.setShadow(offset:CGSize(width:d*0.5,height:-d),blur:b,color:color(0x0c100e,0.72).cgColor)}
func clamp(_ f:CGFloat)->CGFloat {min(1,max(0,f))}
func ease(_ f:CGFloat)->CGFloat {let x=clamp(f);return x*x*(3-2*x)}
var seed:UInt64=51
func rand()->CGFloat{seed=seed &* 6364136223846793005 &+ 1;return CGFloat(seed>>40)/16777216}
func grain(_ count:Int,_ w:CGFloat,_ h:CGFloat,_ col:NSColor){
 for _ in 0..<count {rect(rand()*w,rand()*h,rand()*5+1,rand()*2+0.3,col)}
}
func key(_ n:Int)->CGFloat{CGFloat(n)}
for n in 0..<144 {autoreleasepool {
 seed=51
 let t=key(n)
 g.saveGState()
 rect(0,0,1920,1080,black)
 let hit:CGFloat=n<38 ? 0:exp(-(t-38)*0.45)*cos((t-38)*2)
 let z=1.02+0.047*ease((t-10)/113)+0.012*hit
 g.translateBy(x:960,y:540-9*hit);g.scaleBy(x:z,y:z);g.translateBy(x:-960,y:-540)
 grad(-100,-100,2150,1300,[0x0e1a19,0x533422,0x39251b,0x121e1a],15)
 for _ in 0..<650 {rect(0,rand()*1080,2000,rand()*5,color(0x120f0b,rand()*0.28))}
 // Desk blotter with a stitched border
 rect(92,-80,1736,1240,color(0x132e2c),55)
 stroke(112,-55,1696,1190,color(0x84653e),3,50)
 g.saveGState();g.translateBy(x:265,y:20);g.rotate(by:-0.037)
 g.saveGState();shadow(23,26)
 rect(-20,-140,1480,1120,color(0xaa6e33),18)
 rect(940,953,420,83,color(0xba8145),15)
 g.restoreGState()
 for k in 0..<5 {rect(13+CGFloat(k)*3,-150,1400,1091+CGFloat(k)*4,color(k%2==0 ? 0x9b7f53:0xd1b880))}
 g.rotate(by:0.084)
 grad(18,-175,1380,1090,[0xb49867,0xedd9af,0xe4cd9a],73)
 grain(6400,1396,911,color(0x573616,0.09))
 rect(75,790,1250,5,ink);rect(75,779,1250,2,ink)
 txt("PREMATURE DEATHS",78,801,60)
 txt("INTAKE   /   01",1040,808,32,ink,"CourierNewPS-BoldMT")
 // Pinned identification photo
 g.saveGState();g.translateBy(x:75,y:211);g.rotate(by:-0.074)
 g.saveGState();shadow(8,12);rect(0,0,388,515,color(0xffedc8));g.restoreGState()
 photo.draw(in:NSRect(x:14,y:16,width:360,height:482),from:NSRect(x:photo.size.width*0.035,y:0,width:photo.size.width*0.313,height:photo.size.height),operation:.sourceOver,fraction:1)
 g.saveGState();shadow(3,3);stroke(55,440,34,132,color(0x776749),8,16);stroke(53,442,34,132,color(0xd5c7a4),3,16);g.restoreGState()
 g.restoreGState()
 let mono="CourierNewPS-BoldMT"
 txt("NAME",540,714,28,ink,mono);txt("CRISTIAN",539,616,86)
 rect(540,611,767,2,color(0x827053))
 txt("CAUSE OF DEATH",540,571,29,ink,mono)
 txt("PIANO",536,419,136)
 rect(540,432,767,2,color(0x827053))
 txt("DESTINATION",540,386,29,ink,mono)
 rect(540,193,767,2,color(0x827053))
 for i in 0..<24 {rect(550+CGFloat(i)*31,87,22,3,color(0x6b5b43))}
 // Ink and wood share an impact point.
 g.saveGState();g.translateBy(x:912,y:291);g.rotate(by:0.067)
 if n>=38 {
  stroke(-373,-80,746,160,rust,9,9);stroke(-361,-68,722,136,rust,3,6)
  txt("MUSIC DEPARTMENT",0,-58,99,rust,"DINCondensed-Bold",true)
  g.saveGState();g.translateBy(x:-376,y:-84);grain(2100,752,168,color(0xe6cf9d,0.48));g.restoreGState()
 }
 if n>=31 && n<=48 {
  let lift=n<38 ? 1-pow((t-31)/7,2):pow(max(0,(t-40)/8),1.6)
  g.translateBy(x:250*lift,y:940*lift);g.rotate(by:-0.2*lift)
  let sc=1+lift*0.6;g.scaleBy(x:sc,y:sc)
  g.saveGState();shadow(12+80*lift,11+65*lift);rect(-402,-96,804,192,black,12);g.restoreGState()
  rect(-397,-83,794,195,color(0x502716),15)
  grad(-391,-56,782,165,[0x552612,0x955227,0x663015,0xce8e4d,0x713514],90)
  stroke(-378,-45,756,142,color(0x411f0e),4,5)
  g.saveGState();shadow(19,18)
  rect(-138,-37,276,144,color(0x29180f),58)
  grad(-86,38,172,250,[0x190f0b,0x6f3119,0x994928,0x321b12,0x170f0c])
  rect(-135,208,270,200,color(0x281810),90)
  g.restoreGState()
  NSGradient(colors:[color(0xd18b52),color(0x733116),color(0x1c1410)])!.draw(in:NSBezierPath(ovalIn:NSRect(x:-138,y:223,width:276,height:201)),relativeCenterPosition:NSPoint(x:-0.36,y:0.5))
 }
 g.restoreGState();g.restoreGState()
 // Brass pen
 g.saveGState();g.translateBy(x:1654,y:112);g.rotate(by:-0.135);shadow(10,8)
 rect(0,0,45,728,black,21);grad(3,23,39,679,[0x0d1716,0x49493a,0x13201d,0x060f0f])
 for y:CGFloat in [33,408,422,677]{grad(0,y,45,12,[0x865328,0xffdfa0,0x95602f])}
 rect(10,491,7,165,color(0xbb9357),4);g.restoreGState()
 NSGradient(colors:[color(0x301d09,0),color(0x170f06,0.09),color(0x010e11,0.87)])!.draw(in:NSRect(x:-150,y:-150,width:2220,height:1380),relativeCenterPosition:NSPoint(x:0,y:0.09))
 g.restoreGState()
 // Opaque cloth crossing the lens
 if n>=125 {
  let f=ease((t-125)/16)
  g.saveGState();g.translateBy(x:0,y:1205-1530*f)
  let p=NSBezierPath();p.move(to:.init(x:-30,y:100));p.curve(to:.init(x:1950,y:-20),controlPoint1:.init(x:450,y:-430),controlPoint2:.init(x:1240,y:445));p.line(to:.init(x:1950,y:1900));p.line(to:.init(x:-30,y:1900));p.close()
  shadow(72,93);color(0x060908).setFill();p.fill();p.addClip()
  g.rotate(by:-0.18);grad(-600,-600,3300,3000,[0x080c0c,0x17211f,0x040708,0x0e1516,0x030504,0x202826,0x050807,0x121b1a,0x020505],6)
  g.restoreGState();rect(0,0,1920,1080,color(0x000000,ease((t-136)/7)))
 }
 FileHandle.standardOutput.write(Data(bytes:frame.bitmapData!,count:1920*1080*4))
}}
