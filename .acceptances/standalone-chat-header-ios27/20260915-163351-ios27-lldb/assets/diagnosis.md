# iOS 27 chat header diagnosis

- `RNSScreen` is the active `RNSNavigationController.topViewController`.
- `contentScrollView(for: .top)` and `contentScrollView(for: .bottom)` both return the same native `ChatCollectionView` instance.
- `navigationItem.titleView` is the expected two-line `UIButton` with the session title, project name, and machine name.
- The source now requests `.automatic` for both collection edge effects. Once attached to the hierarchy, iOS 27 resolves that policy to the effective soft sampled-background style for this context; seeing `style=soft` in the final UIKit description is the resolved result, not evidence that the old explicit assignment remains.
- Full-resolution captures from the real swipe show a clear bar at the true top, then a smooth system blur/fade as transcript content moves underneath without displacing the title or actions.

Therefore the missing behavior was not caused by TitleView failing to participate in detection. The relevant detection API is the view controller's registered content scroll view; the change restores UIKit's automatic policy instead of forcing the transcript edge style.
