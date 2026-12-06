import Foundation
import Vision
import CoreImage
// usage: facemarks input.jpg  -> prints "cx eyes_y chin_y" of the largest face, in pixels from the top-left:
// the face's centre line, the height of the eyes, and the lowest point of the face outline (the chin)
let url = URL(fileURLWithPath: CommandLine.arguments[1])
guard let ci = CIImage(contentsOf: url) else { fatalError("cannot read") }
let req = VNDetectFaceLandmarksRequest()
try VNImageRequestHandler(ciImage: ci, options: [:]).perform([req])
guard let f = req.results?.max(by: { $0.boundingBox.width < $1.boundingBox.width }), let lm = f.landmarks,
      let le = lm.leftPupil ?? lm.leftEye, let re = lm.rightPupil ?? lm.rightEye, let fc = lm.faceContour else { fatalError("no landmarks") }
let W = ci.extent.width, H = ci.extent.height
func pts(_ r: VNFaceLandmarkRegion2D) -> [CGPoint] { r.pointsInImage(imageSize: CGSize(width: W, height: H)) }
let eyes = pts(le) + pts(re)
let ey = eyes.map { $0.y }.reduce(0, +) / CGFloat(eyes.count)
let ex = eyes.map { $0.x }.reduce(0, +) / CGFloat(eyes.count)
let chin = pts(fc).map { $0.y }.min()!
print(Int(ex), Int(H - ey), Int(H - chin))
