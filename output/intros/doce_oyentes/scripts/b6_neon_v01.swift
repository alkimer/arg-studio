import AppKit
let img=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:1920,pixelsHigh:1080,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
let ctx=NSGraphicsContext(bitmapImageRep:img)!
NSGraphicsContext.current=ctx
let g=ctx.cgContext
g.translateBy(x:548,y:690);g.rotate(by:0.06);g.concatenate(CGAffineTransform(a:1,b:0,c:0.04,d:1,tx:0,ty:0))
func color(_ r:CGFloat,_ g:CGFloat,_ b:CGFloat)->NSColor { NSColor(srgbRed:r/255,green:g/255,blue:b/255,alpha:1) }
let cyan=color(125,234,215), warm=color(255,116,72)
let panel=NSBezierPath(roundedRect:CGRect(x:-239,y:-139,width:478,height:278),xRadius:34,yRadius:34)
g.setShadow(offset:CGSize(width:2,height:-9),blur:20,color:NSColor.black.cgColor)
color(15,31,31).setFill();panel.fill()
let ring=NSBezierPath(roundedRect:CGRect(x:-221,y:-121,width:442,height:242),xRadius:22,yRadius:22)
func neon(_ p:NSBezierPath,_ hue:NSColor,_ core:NSColor,_ w:CGFloat) {
 p.lineJoinStyle = .round;p.lineCapStyle = .round
 for blur:CGFloat in [45,20,8,2] {
 g.setShadow(offset:.zero,blur:blur,color:hue.cgColor)
 (blur>3 ? hue : core).setStroke();p.lineWidth=blur>3 ? w:w*0.59;p.stroke()
 }
}
neon(ring,cyan,color(218,255,236),6)
let num=NSBezierPath()
num.move(to:CGPoint(x:6,y:36));num.curve(to:CGPoint(x:85,y:33),controlPoint1:CGPoint(x:4,y:94),controlPoint2:CGPoint(x:85,y:94))
num.curve(to:CGPoint(x:5,y:-72),controlPoint1:CGPoint(x:84,y:-5),controlPoint2:CGPoint(x:22,y:-24))
num.line(to:CGPoint(x:89,y:-72))
num.move(to:CGPoint(x:112,y:72));num.line(to:CGPoint(x:191,y:72));num.line(to:CGPoint(x:132,y:-72))
neon(num,warm,color(255,221,179),11)
let bar=NSBezierPath()
func line(_ pts:[(Int,Int)]) {for (i,v) in pts.enumerated(){let p=CGPoint(x:v.0,y:v.1);if i==0{bar.move(to:p)}else{bar.line(to:p)}}}
line([(-192,-39),(-192,39),(-167,39),(-157,30),(-157,10),(-167,1),(-189,1)])
line([(-167,1),(-154,-9),(-154,-29),(-164,-39),(-192,-39)])
line([(-138,-39),(-119,39),(-114,39),(-95,-39)])
line([(-130,-12),(-104,-12)])
line([(-78,-39),(-78,39),(-52,39),(-41,28),(-41,8),(-52,-2),(-77,-2)])
line([(-62,-2),(-39,-39)])
neon(bar,cyan,color(217,255,235),7)
try! img.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:CommandLine.arguments[1]))
