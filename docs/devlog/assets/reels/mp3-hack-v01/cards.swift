import AppKit
let W=1080, H=1920
let out=CommandLine.arguments[1]
let bg = NSColor(calibratedRed:0.035,green:0.065,blue:0.066,alpha:1)
let ivory=NSColor(calibratedRed:0.98,green:0.91,blue:0.76,alpha:1)
let orange=NSColor(calibratedRed:1,green:0.55,blue:0.22,alpha:1)
let muted=NSColor(calibratedRed:0.60,green:0.71,blue:0.66,alpha:1)
func box(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ c:NSColor) {
    c.setFill(); NSBezierPath(rect:NSRect(x:x,y:CGFloat(H)-y-h,width:w,height:h)).fill()
}
func line(_ s:String,_ y:CGFloat,_ size:CGFloat,_ color:NSColor, _ fontName:String="DINCondensed-Bold") {
    let font=NSFont(name:fontName,size:size) ?? NSFont.boldSystemFont(ofSize:size)
    let attr:[NSAttributedString.Key:Any]=[.font:font,.foregroundColor:color]
    let sz=(s as NSString).size(withAttributes:attr)
    (s as NSString).draw(at:NSPoint(x:(CGFloat(W)-sz.width)/2,y:CGFloat(H)-y-sz.height),withAttributes:attr)
}
func card(_ name:String,_ top:[String],_ bottom:String,_ imageY:CGFloat,_ imageH:CGFloat) {
    let img=NSImage(size:NSSize(width:W,height:H))
    img.lockFocus()
    box(0,0,CGFloat(W),CGFloat(H),bg)
    box(100,252,880,4,orange)
    for (i,t) in top.enumerated(){line(t,298+CGFloat(i)*105,107,i==top.count-1 ? orange:ivory)}
    box(0,imageY-3,1080,imageH+6,NSColor(calibratedRed:0.15,green:0.22,blue:0.20,alpha:1))
    line(bottom,1490,51,ivory)
    line("@ALKIMER80",1595,33,muted,"HelveticaNeue-Bold")
    img.unlockFocus()
    let data=NSBitmapImageRep(data:img.tiffRepresentation!)!.representation(using:.png,properties:[:])!
    try! data.write(to:URL(fileURLWithPath:out+"/"+name+".png"))
}
card("hook",["THE WORLD","FORGOT MUSIC."],"THIS MP3 PLAYER CAN HELP.",600,820)
card("pick",["PICK A SONG."],"I DON’T LOOK BACK  /  MGO",685,608)
card("hack",["HACK THE","SPEAKER."],"REAL MUSIC IS THE WEAPON.",600,820)
card("back",["BRING REAL","MUSIC BACK."],"#SAVETHEMUSIC",600,820)
card("outro",[],"FOLLOW THE DEVELOPMENT",400,1080)
