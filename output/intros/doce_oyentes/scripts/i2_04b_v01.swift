// Capas de I2. La pose B2 y la calle permanecen intactas en disco.
import AppKit
let face=NSImage(contentsOfFile:"arte/C-CINE/01B-Cristian-44-B2-frente-tres-cuartos-perfil-v01.png")!
let street=NSImage(contentsOfFile:CommandLine.arguments[1])!
let frame=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:1920,pixelsHigh:1080,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
let g=NSGraphicsContext(bitmapImageRep:frame)!.cgContext
g.translateBy(x:0,y:1080);g.scaleBy(x:1,y:-1)
NSGraphicsContext.current=NSGraphicsContext(cgContext:g,flipped:true)
g.interpolationQuality = .high
typealias P=CGPoint
func c(_ v:Int,_ a:CGFloat=1)->NSColor{NSColor(srgbRed:CGFloat(v>>16)/255,green:CGFloat((v>>8)&255)/255,blue:CGFloat(v&255)/255,alpha:a)}
func image(_ im:NSImage,_ r:NSRect){
 im.draw(in:r,from:.zero,operation:.sourceOver,fraction:1,respectFlipped:true,hints:nil)
}
func shape(_ xy:[CGFloat])->NSBezierPath {
 let p=NSBezierPath();p.move(to:P(x:xy[0],y:xy[1]))
 for i in stride(from:2,to:xy.count,by:2){p.line(to:P(x:xy[i],y:xy[i+1]))}
 p.close();return p
}
func line(_ p:NSBezierPath,_ w:CGFloat,_ col:NSColor){p.lineWidth=w;p.lineCapStyle = .round;col.setStroke();p.stroke()}
func paint(_ p:NSBezierPath,_ col:NSColor){col.setFill();p.fill()}
let silhouette=shape([38,625,65,567,111,510,125,496,125,488,143,452,154,450,157,438,169,438,175,418,154,413,157,392,132,403,151,379,114,377,127,358,115,328,106,300,102,321,89,304,87,278,53,275,79,266,91,251,66,254,91,237,96,224,80,229,91,218,64,211,54,190,81,201,98,189,119,157,134,142,110,148,146,119,167,111,122,111,92,123,128,103,158,104,173,111,156,84,158,68,170,53,161,78,186,103,175,75,191,63,190,88,205,72,235,55,287,47,304,30,302,12,311,23,308,44,295,57,266,71,294,70,325,77,299,77,348,88,368,78,354,94,391,111,385,125,407,140,398,138,422,166,406,153,424,188,425,211,414,185,405,226,398,238,397,249,388,262,389,267,401,282,410,300,422,318,421,326,414,332,400,337,398,343,403,357,395,366,400,376,393,384,393,392,398,405,396,420,388,430,377,434,347,429,332,429,323,437,317,468,304,489,296,509,337,540,334,565,343,584,360,625])
let bounds=NSRect(x:0,y:0,width:1920,height:1080)
for n in 0..<96 {autoreleasepool {
 let t=CGFloat(n)/95, step=CGFloat(n)*CGFloat.pi/13.4
 let bob=sin(2*step)*8+cos(2*step+0.55)*2
 let tilt=0.012*sin(2*step+0.6)+0.035*sin(t*4.7)+0.065
 let s=1.97+0.21*t
 let x=740+100*t+8*sin(step), y=540+13*t+bob
 image(street,NSRect(x:-560*t,y:-60-172*t,width:2650,height:1546))
 g.saveGState();g.translateBy(x:x,y:y);g.scaleBy(x:s,y:s);g.rotate(by:tilt);g.translateBy(x:-230,y:-305)
 g.saveGState();silhouette.addClip()
 image(face,NSRect(x:-1000,y:0,width:1500,height:625))
 let lid:CGFloat=[29,30,31,32,33,78,79,80,81,82].contains(n) ? ([29,33,78,82].contains(n) ? 0.55:1):0
 if lid>0{
 let p=NSBezierPath();p.move(to:P(x:341,y:272));p.curve(to:P(x:374,y:260),controlPoint1:P(x:357,y:259),controlPoint2:P(x:369,y:258));p.line(to:P(x:374,y:275));p.line(to:P(x:357,y:276));p.close();paint(p,c(0x965e3b,lid))
 let l=NSBezierPath();l.move(to:P(x:342,y:272));l.curve(to:P(x:375,y:273),controlPoint1:P(x:355,y:275),controlPoint2:P(x:363,y:277));line(l,2,c(0x28190f,lid))
 }
 let shoulder=CGFloat(4)*sin(step+0.5)
 g.saveGState();g.translateBy(x:shoulder,y:2*cos(step))
 shape([58,622,99,538,145,492,198,507,250,588,261,625]).addClip()
 image(face,NSRect(x:-1000,y:0,width:1500,height:625))
 g.restoreGState()
 g.restoreGState()
 // Wire hangs toward lapel, lagging the stride.
 let wire=NSBezierPath();wire.move(to:P(x:236,y:316))
 wire.curve(to:P(x:293+6*sin(step-0.3),y:491),controlPoint1:P(x:244,y:361),controlPoint2:P(x:254+9*sin(step-0.8),y:448-bob))
 wire.curve(to:P(x:317+12*sin(step-1),y:649),controlPoint1:P(x:329+5*sin(step),y:530),controlPoint2:P(x:312+13*sin(step-1.2),y:595))
 g.setShadow(offset:CGSize(width:2,height:-2),blur:2,color:c(0x170e0b,0.8).cgColor)
 line(wire,2.6,c(0x665347));line(wire,1.55,c(0xefe2c4))
 paint(NSBezierPath(roundedRect:NSRect(x:232,y:305,width:6,height:23),xRadius:3,yRadius:3),c(0xb8a58b))
 let bud=NSBezierPath(ovalIn:NSRect(x:225,y:297,width:15,height:17))
 NSGradient(colors:[c(0xfff6d8),c(0xe4d8bb),c(0x938779)])!.draw(in:bud,relativeCenterPosition:P(x:-0.38,y:-0.52))
 paint(NSBezierPath(ovalIn:NSRect(x:228,y:302,width:3,height:5)),c(0x504840))
 g.restoreGState()
 // Light leaking around the temple, then an out-of-frame shadow.
 let glow=NSGradient(colors:[c(0xff9b42,0.26),c(0xff9d42,0)])!
 let sun=P(x:740-530*t,y:90);glow.draw(fromCenter:sun,radius:0,toCenter:sun,radius:765,options:[])
 NSGradient(colors:[c(0x081315,0),c(0x081315,0.06),c(0x03131a,0.56)])!.draw(in:bounds,relativeCenterPosition:.zero)
 if n>=74 {
  let edge=pow(CGFloat(n-74)/21,1.45)*2280-600
  g.saveGState();g.translateBy(x:edge,y:0);g.rotate(by:-0.24)
  NSGradient(colors:[c(0x04151c,0.61),c(0x04151c,0)])!.draw(from:P(x:-200,y:0),to:P(x:350,y:0),options:[.drawsBeforeStartingLocation])
  g.restoreGState()
 }
 FileHandle.standardOutput.write(Data(bytes:frame.bitmapData!,count:1920*1080*4))
}}
