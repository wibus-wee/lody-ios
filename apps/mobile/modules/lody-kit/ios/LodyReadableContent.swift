import UIKit

enum LodyReadableContent {
  static let maximumWidth: CGFloat = 760

  static func width(in containerWidth: CGFloat, minimumInset: CGFloat) -> CGFloat {
    min(maximumWidth, max(1, containerWidth - minimumInset * 2))
  }

  static func inset(in containerWidth: CGFloat, minimum: CGFloat) -> CGFloat {
    max(minimum, (containerWidth - maximumWidth) / 2)
  }
}
