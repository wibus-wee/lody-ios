## 本轮结论

iOS 27 实机路径（模拟器运行生产 NativeChat 组件）通过。导航栏在真正顶部保持清透，滚动后由系统平滑进入模糊与渐隐；双行标题和操作按钮没有跳动或消失。LLDB 同时确认 TitleView 与上下边缘观察对象均挂在当前顶层 RNSScreen 上。

## Verification

- Xcode 27.0 beta 5、iOS 27.0 Simulator，正常签名 Debug build：通过。
- `pnpm check`：通过。
- `pnpm bundle`：通过。
- 现有 `layout` 全量检查未全绿：简中轮次把系统 AX role `导航栏` 与脚本写死的 `Nav bar` 比较；英文轮次继续执行后卡在既有的 folded-process fixture 断言。截图与 AX 树都显示本次关注的双行标题存在，因此没有把这两个脚本问题算成本轮产品验收失败。

## 后续

单独修正 `layout.py` 的本地化 role 判断与 folded-process fixture，可恢复该全量回归检查；不影响本轮 iOS 27 导航栏结论。
