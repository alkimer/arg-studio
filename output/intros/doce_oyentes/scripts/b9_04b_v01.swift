// Desde la intro: swift scripts/b9_04b_v01.swift <directorio temporal>
import AppKit
typealias P = CGPoint
func c(_ rgb:Int, _ a:CGFloat=1)->NSColor { NSColor(srgbRed:CGFloat(rgb>>16)/255,green:CGFloat((rgb>>8)&255)/255,blue:CGFloat(rgb&255)/255,alpha:a) }
let cream=c(0xffefd2), ink=c(0x08191c), gold=c(0xffa14b), red=c(0xc2552d)
func rect(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ r:CGFloat,_ color:NSColor){
 color.setFill();NSBezierPath(roundedRect:NSRect(x:x,y:y,width:w,height:h),xRadius:r,yRadius:r).fill()
}
func label(_ s:String,_ x:CGFloat,_ y:CGFloat,_ size:CGFloat,_ col:NSColor){
 let f=NSFont(name:"DINCondensed-Bold",size:size) ?? NSFont.boldSystemFont(ofSize:size)
 let a:[NSAttributedString.Key:Any]=[.font:f,.foregroundColor:col]
 let z=s.size(withAttributes:a)
 s.draw(at:P(x:x-z.width/2,y:y-z.height/2),withAttributes:a)
}
let path:[P]=[(510,389),(454,354),(419,322),(382,286),(350,260),(310,243),(261,229),(222,216),(194,199),(174,179),(155,151),(132,124),(104,105)].map{P(x:$0.0,y:$0.1)}
func pos(_ t:CGFloat)->P{
 let u=min(t,0.99999)*CGFloat(path.count-1),i=Int(u),f=u-CGFloat(i)
 return P(x:(path[i].x*(1-f)+path[i+1].x*f)*2.4,y:(path[i].y*(1-f)+path[i+1].y*f)*2.4)
}
for n in 0..<48 { autoreleasepool {
 let img=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:1920,pixelsHigh:1080,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
 let ctx=NSGraphicsContext(bitmapImageRep:img)!
 NSGraphicsContext.current=ctx
 let g=ctx.cgContext;g.translateBy(x:0,y:1080);g.scaleBy(x:1,y:-1)
 NSGraphicsContext.current=NSGraphicsContext(cgContext:g,flipped:true)
 NSGradient(starting:c(0x051419,0),ending:c(0x051419,0.8))!.draw(in:NSRect(x:0,y:0,width:1920,height:1080),angle:0)
 let t=CGFloat(n)/47
 for k in 0...Int(t*82) {if k%3==0 {let q=pos(CGFloat(k)/82);rect(q.x-6,q.y-6,12,12,6,gold)}}
 let q=pos(t)
 g.saveGState();g.translateBy(x:q.x,y:q.y)
 rect(-106,-14,212,30,15,c(0,0.55))
 g.translateBy(x:0,y:sin(CGFloat(n)*0.9)*2)
 rect(-98,-103,196,95,15,ink);rect(-92,-97,184,80,11,cream)
 rect(-101,-64,65,49,9,cream);rect(-87,-88,39,36,5,ink)
 rect(-81,-84,27,19,3,c(0x427578))
 rect(-100,-45,192,25,4,red);rect(-102,-38,14,11,4,cream)
 rect(-107,-24,211,12,4,ink);rect(-34,-91,4,68,1,ink)
 rect(-54,-113,132,10,3,ink);rect(-40,-129,72,17,4,c(0x985035));rect(36,-125,34,13,3,ink)
 for x:CGFloat in [-60,60] {rect(x-21,-36,42,42,21,ink);rect(x-11,-26,22,22,11,cream);rect(x-6,-21,12,12,6,ink)}
 g.restoreGState()
 label("FOUR TOURS.",1364,351,202,ink);label("FOUR TOURS.",1360,345,202,cream)
 for i in 0...n/12 {
  let x=CGFloat(1135+i*150), y:CGFloat=533
  let r:CGFloat=52+max(0,CGFloat(3-(n-i*12)))*6
  let ring=NSBezierPath(ovalIn:NSRect(x:x-r,y:y-r,width:2*r,height:2*r))
  ink.setFill();ring.fill();gold.setStroke();ring.lineWidth=6;ring.stroke()
  label(String(i+1),x,y+3,r*1.34,gold)
 }
 NSGraphicsContext.current=nil
 try! img.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:CommandLine.arguments[1]+"/\(n).png"))
}}
