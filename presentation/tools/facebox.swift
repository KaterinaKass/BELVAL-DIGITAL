import Foundation
import Vision
import CoreImage
// usage: facebox input.jpg  -> prints "x y w h" of the largest face, in pixels from the top-left
let url = URL(fileURLWithPath: CommandLine.arguments[1])
guard let ci = CIImage(contentsOf: url) else { fatalError("cannot read") }
let req = VNDetectFaceRectanglesRequest()
try VNImageRequestHandler(ciImage: ci, options: [:]).perform([req])
guard let f = req.results?.max(by: { $0.boundingBox.width < $1.boundingBox.width }) else { fatalError("no face") }
let W = ci.extent.width, H = ci.extent.height, b = f.boundingBox
print(Int(b.minX * W), Int((1 - b.maxY) * H), Int(b.width * W), Int(b.height * H))
