import PDFKit

// Each strip uses PDF points measured from the top left of an upright Safari export.
let args = Array(CommandLine.arguments.dropFirst())
guard args.count >= 6, (args.count - 2) % 4 == 0,
      let width = Int(args[1]), width > 0 else {
    fatalError("Usage: swift capture.swift output.png width input.pdf x y height [input.pdf x y height ...]")
}
var strips: [(PDFDocument, Int, Int, Int)] = []
for i in stride(from: 2, to: args.count, by: 4) {
    guard let doc = PDFDocument(url: URL(fileURLWithPath: args[i])),
          doc.pageCount == 1, let page = doc.page(at: 0), page.rotation == 0,
          let x = Int(args[i+1]), let y = Int(args[i+2]), let h = Int(args[i+3]),
          x >= 0, y >= 0, h > 0,
          x + width <= Int(page.bounds(for: .mediaBox).width),
          y + h <= Int(page.bounds(for: .mediaBox).height)
    else { fatalError("Check page dimensions and crop bounds for " + args[i]) }
    strips.append((doc, x, y, h))
}
let height = strips.reduce(0) { $0 + $1.3 }
let scale = max(2, Int(ceil(2400.0 / Double(width))))
let ctx = CGContext(data: nil, width: width * scale, height: height * scale,
                    bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(),
                    bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
ctx.scaleBy(x: CGFloat(scale), y: CGFloat(scale))
ctx.setFillColor(CGColor.white)
ctx.fill(CGRect(x: 0, y: 0, width: width, height: height))
var bottom = height
for (doc, x, y, h) in strips {
    let page = doc.page(at: 0)!
    bottom -= h
    ctx.saveGState()
    ctx.clip(to: CGRect(x: 0, y: bottom, width: width, height: h))
    ctx.translateBy(x: -CGFloat(x), y: CGFloat(bottom+h+y) - page.bounds(for: .mediaBox).height)
    ctx.drawPDFPage(page.pageRef!)
    ctx.restoreGState()
}
let data = NSBitmapImageRep(cgImage: ctx.makeImage()!).representation(using: .png, properties: [:])!
try data.write(to: URL(fileURLWithPath: args[0]), options: .withoutOverwriting)
