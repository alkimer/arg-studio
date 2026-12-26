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
func make(_ name:String,_ lines:[String]) {
    let img=NSImage(size:NSSize(width:W,height:H))
    img.lockFocus(); state=1987
    rect(0,0,1080,1920,black)
    // A few faded strokes echo the red/petrol/cream palette of the approved poster.
    brush(-80,78,640,30,teal.withAlphaComponent(0.48),-105)
    brush(640,98,510,28,red.withAlphaComponent(0.40),-80)
    brush(40,230,1000,182,red,-30)
    text("CONOCÉ A WIPI.",306,166,cream,910,1.7)
    grain(65,230,945,170,750)
    // Main viewport covers y=420..1448. Distressed outer trim remains visible.
    rect(0,412,1080,10,cream.withAlphaComponent(0.83))
    rect(0,1448,1080,8,cream.withAlphaComponent(0.83))
    if !lines.isEmpty {
        brush(54,1470,972,176,cream,-12)
        if lines.count==1 { text(lines[0],1550,81,black,905,0.5) }
        else { text(lines[0],1512,68,black,900,0.4); text(lines[1],1581,70,black,900,0.4) }
        grain(68,1480,944,145,285)
    } else {
        brush(160,1490,760,98,teal,-12)
        text("#SAVETHEMUSIC",1529,73,cream,700,1)
        grain(180,1495,720,85,200)
    }
    text("LA BABOSA    /    @ALKIMER80",1672,42,cream,875,0)
    // Fine poster-paper wear in the non-video background.
    for _ in 0..<820 {
        let x=rand()*1080, y=rand()*1920
        if y<420 || y>1455 {rect(x,y,0.7+rand()*3,0.5+rand()*2,cream.withAlphaComponent(0.10+rand()*0.12))}
    }
    img.unlockFocus()
    let data=NSBitmapImageRep(data:img.tiffRepresentation!)!.representation(using:.png,properties:[:])!
    try! data.write(to:URL(fileURLWithPath:out+"/"+name+".png"))
}
make("01",["TE MUDASTE A","BAHÍA BLANCA."])
make("02",["TE LLEVASTE LAS GUITARRAS."])
make("03",["HASTA TE LLEVASTE","EL ALARGUE."])
make("04",["Y A MÍ ME DEJASTE ACÁ."])
make("05",["¡SIN RENCORES!","¡TODO VERDE, HERMANO!"])
make("06",["TODOS NOS EQUIVOCAMOS.","LOS AMIGOS DE VERDAD NOS PERDONAN."])
make("cover",[])
