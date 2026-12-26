import AppKit
let W=1080, H=1920
let out=CommandLine.arguments[1]
let black=NSColor(srgbRed:0.055,green:0.047,blue:0.045,alpha:1)
let cream=NSColor(srgbRed:0.97,green:0.85,blue:0.62,alpha:1)
let red=NSColor(srgbRed:0.76,green:0.09,blue:0.055,alpha:1)
let teal=NSColor(srgbRed:0.12,green:0.29,blue:0.29,alpha:1)
var state:UInt64=1987
func rand()->CGFloat { state=state &* 6364136223846793005 &+ 1; return CGFloat((state >> 40) & 0xffffff)/CGFloat(0xffffff) }
func rect(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ c:NSColor){
    c.setFill(); NSBezierPath(rect:NSRect(x:x,y:CGFloat(H)-y-h,width:w,height:h)).fill()
}
func p(_ x:CGFloat,_ y:CGFloat)->NSPoint { NSPoint(x:x,y:CGFloat(H)-y) }
func brush(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ c:NSColor,_ slant:CGFloat = -23) {
    let b=NSBezierPath()
    b.move(to:p(x,y+12))
    let n=70
    for i in 0...n { let t=CGFloat(i)/CGFloat(n); b.line(to:p(x+w*t,y+slant*t+(rand()-0.5)*10)) }
    for i in 0...16 { let t=CGFloat(i)/16; b.line(to:p(x+w+(rand()-0.5)*18,y+slant+h*t)) }
    for i in (0...n).reversed() { let t=CGFloat(i)/CGFloat(n); b.line(to:p(x+w*t,y+h+slant*t+(rand()-0.5)*13)) }
    for i in (0...15).reversed(){let t=CGFloat(i)/16; b.line(to:p(x+(rand()-0.5)*17,y+h*t))}
    b.close(); c.setFill(); b.fill()
    // Thin streaks, like dry paint at the edge of a screen-printed poster.
    for _ in 0..<180 {
        let xx=x+rand()*w, yy=y+slant*(xx-x)/w+(rand()<0.5 ? rand()*15 : h-rand()*14)
        rect(xx,yy,12+rand()*47,0.6+rand()*2.5,black.withAlphaComponent(0.35+rand()*0.4))
    }
}
func text(_ s:String,_ cy:CGFloat,_ size:CGFloat,_ color:NSColor,_ max:CGFloat=930,_ tilt:CGFloat=0) {
    var fs=size
    func attrs(_ point:CGFloat) -> [NSAttributedString.Key:Any] {
        [.font:NSFont(name:"AvenirNextCondensed-HeavyItalic",size:point) ?? NSFont.boldSystemFont(ofSize:point),.foregroundColor:color]
    }
    var a=attrs(fs)
    var z=(s as NSString).size(withAttributes:a)
    if z.width>max {fs *= max/z.width; a=attrs(fs); z=(s as NSString).size(withAttributes:a)}
    NSGraphicsContext.saveGraphicsState()
    let tr=NSAffineTransform()
    tr.translateX(by:540,yBy:CGFloat(H)-cy)
    tr.rotate(byDegrees:tilt)
    tr.concat()
    (s as NSString).draw(at:NSPoint(x:-z.width/2,y:-z.height/2),withAttributes:a)
    NSGraphicsContext.restoreGraphicsState()
}
func grain(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ count:Int) {
    for _ in 0..<count {
        let xx=x+rand()*w, yy=y+rand()*h
        rect(xx,yy,1+rand()*7,0.6+rand()*2.5,black.withAlphaComponent(0.16+rand()*0.43))
    }
}

let img=NSImage(size:NSSize(width:W,height:H))
img.lockFocus(); state=1987
rect(0,0,1080,1920,black)
brush(-100,75,700,25,teal.withAlphaComponent(0.5),-75)
brush(660,70,590,25,red.withAlphaComponent(0.45),-65)
text("LOS ESCENARIOS",156,108,cream,920,1.4)
brush(45,218,990,140,red,-23)
text("EXISTEN DE VERDAD.",280,115,cream,920,1.4)
grain(55,225,970,120,540)
brush(260,365,560,58,cream,-7)
text("EN EL JUEGO",390,47,black,500,0.6)
rect(0,426,1080,5,cream)
rect(0,1039,1080,5,cream)
brush(260,1058,560,58,teal,-7)
text("EN LA VIDA REAL",1083,47,cream,500,0.6)
rect(0,1118,1080,5,cream)
rect(0,1682,1080,5,cream)
text("FELIPE SOLÁ · BUENOS AIRES, ARGENTINA",1714,40,cream,980,0)
text("Foto: Google Maps / Street View · agosto 2025",1755,28,cream,920,0)
text("LA BABOSA  /  @ALKIMER80",1807,42,cream,920,0.3)
for _ in 0..<510 {
    let x=rand()*1080, y=rand()*1920
    if y<425 || (y>1044 && y<1118) || y>1687 {rect(x,y,0.7+rand()*3,0.5+rand()*2,cream.withAlphaComponent(0.10+rand()*0.12))}
}
img.unlockFocus()
let data=NSBitmapImageRep(data:img.tiffRepresentation!)!.representation(using:.png,properties:[:])!
try! data.write(to:URL(fileURLWithPath:out+"/card.png"))
