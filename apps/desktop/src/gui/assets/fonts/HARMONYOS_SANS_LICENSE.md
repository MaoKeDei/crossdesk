# HarmonyOS Sans SC 字体授权

`harmonyos_sans_sc_regular.ttf` / `harmonyos_sans_sc_bold.ttf` 及其 `*.h` 内嵌数据，
来自华为发布的 **HarmonyOS Sans**（家族名 `HarmonyOS Sans SC`）。

- 来源：<https://developer.huawei.com/consumer/cn/doc/design-guides/font-0000001828772001>
- 授权：华为自定义的免费商用协议（非 SIL OFL）。允许自由使用、复制、合并、发布、分发，
  允许嵌入到应用与产品中，无需署名；**不允许修改字形后再以原名称分发**。
  本仓库未修改字形，仅做了子集化（subsetting）与字重实例化（variable font → 400/700 静态实例），
  以控制嵌入体积，属于打包处理，不改变字形本身。
- 体积：两枚字重各约 1.9 MB（GB2312 + 拉丁/标点子集，约 7,778 字符）。
  超出子集范围的字符由 Slint 回退到系统字体渲染。

如需替换为完整字符集，把华为官方可变字体放到本目录并运行
`python3 generate_harmonyos_sans_sc.py`，再调整其中的字符集范围即可。
