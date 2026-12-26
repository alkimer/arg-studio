import AppKit
let W=1080, H=1920
let out=CommandLine.arguments[1]
let bg=NSColor(calibratedRed:0.035,green:0.065,blue:0.066,alpha:1)
let ivory=NSColor(calibratedRed:0.98,green:0.91,blue:0.76,alpha:1)
let orange=NSColor(calibratedRed:1,green:0.55,blue:0.22,alpha:1)
let muted=NSColor(calibratedRed:0.60,green:0.71,blue:0.66,alpha:1)
func box(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ c:NSColor) {
    c.setFill(); NSBezierPath(rect:NSRect(x:x,y:CGFloat(H)-y-h,width:w,height:h)).fill()
}
func line(_ s:String,_ y:CGFloat,_ size:CGFloat,_ color:NSColor, _ fontName:String="DINCondensed-Bold") {
    let font=NSFont(name:fontName,size:size) ?? NSFont.boldSystemFont(ofSize:size)
    let a:[NSAttributedString.Key:Any]=[.font:font,.foregroundColor:color]
    let sz=(s as NSString).size(withAttributes:a)
    (s as NSString).draw(at:NSPoint(x:(CGFloat(W)-sz.width)/2,y:CGFloat(H)-y-sz.height),withAttributes:a)
}
func card(_ name:String,_ top:[String],_ bottom:[String],_ handle:Bool=true) {
    let img=NSImage(size:NSSize(width:W,height:H))
    img.lockFocus()
    box(0,0,CGFloat(W),CGFloat(H),bg)
    box(100,225,880,4,orange)
    for (i,t) in top.enumerated(){line(t,(name=="cover" ? 335 : 257)+CGFloat(i)*100,108,i==top.count-1 ? orange:ivory)}
    box(0,511,1080,944,NSColor(calibratedRed:0.15,green:0.22,blue:0.20,alpha:1))
    for (i,t) in bottom.enumerated(){line(t,1480+CGFloat(i)*54,54,ivory)}
    if handle {line("@ALKIMER80",1630,32,muted,"HelveticaNeue-Bold")}
    img.unlockFocus()
    let d=NSBitmapImageRep(data:img.tiffRepresentation!)!.representation(using:.png,properties:[:])!
    try! d.write(to:URL(fileURLWithPath:out+"/"+name+".png"))
}
card("hook",["EVERY HERO","NEEDS A SIDEKICK."],[])
card("reveal",["MINE IS","A PLANT."],["MEET WIPI."])
card("dialogue",["MINE IS","A PLANT."],["“NO HARD FEELINGS!","ALL GREEN, BRO!”"])
card("hug",["MINE IS","A PLANT."],["MEET WIPI."])
card("cover",["MEET WIPI."],["YOUR NEW FAVORITE SIDEKICK."])
card("outro",[],["A ROCK’N’ROLL POINT & CLICK","FOLLOW THE DEVELOPMENT"])
