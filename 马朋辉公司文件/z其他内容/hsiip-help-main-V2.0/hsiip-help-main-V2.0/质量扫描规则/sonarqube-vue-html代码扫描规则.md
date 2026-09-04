# 一、bug

## 1.“`<!DOCTYPE>`”声明应出现在“`<html>`”标签之前

"`<!DOCTYPE>`" declarations should appear before "`<html>`" tags

该``<!DOCTYPE>``声明告诉网络浏览器页面上正在使用哪个 (X)HTML 版本，以及如何解释各种元素。

验证者也依靠它来了解要执行哪些规则。

它应该始终位于``<html>``标签之前。

不合规代码示例

```
`<html>` `<!-- 不合规 -->`
...
`</html>`
```

合规解决方案

```
`<!DOCTYPE html>`
`<html>` `<!-- 兼容 -->`
...
`</html>`
```

## 2.“`<fieldset>`”标签应该包含“`<legend>`”

"`<fieldset>`" tags should contain a "`<legend>`"

对于使用屏幕阅读器等辅助技术的用户来说，了解每个表单的输入内容可能具有挑战性。单凭输入的标签可能不够：例如，“街道”可能是账单或送货地址的一部分。

每次将焦点放在输入上时，屏幕阅读器都会在标签之前大声读出字段集图例。例如，带有标签“街道”的图例“帐单地址”将读出“帐单地址街道”。图例应该简短，图例和标签中不应重复“您的”，因为这会导致读出“您的地址您的城市”。

不合规代码示例

```
`<fieldset>`                                 `<!-- Noncompliant -->`
  Street: `<input type="text">``<br />`
  Town: `<input type="text">``<br />`
  Country: `<input type="text">``<br />`
`</fieldset>`
```

合规解决方案

```
`<fieldset>`
  `<legend>`Billing address`</legend>`
  Street: `<input type="text">``<br />`
  Town: `<input type="text">``<br />`
  Country: `<input type="text">``<br />`
`</fieldset>`
```

## 3.“`<frames>`”应该有一个“title”属性-禁用

"`<frames>`" should have a "title" attribute

框架允许将不同的网页放在同一个视觉空间中。没有残障的用户可以轻松一次浏览所有框架的内容。但是，使用屏幕阅读器的视障用户只能线性地听到页面内容。

属性`title`用于列出页面的所有框架，使用户能够轻松地在它们之间导航。因此， ``<frame>``和``<iframe>``标签应始终具有`title`属性。

不合规代码示例

```
`<frame src="index.php?p=menu">`                                      `<-- Non-Compliant -->`
`<frame src="index.php?p=home" name="contents">`                      `<-- Non-Compliant -->`
```

合规解决方案

```
`<frame src="index.php?p=menu" title="Navigation menu">`              `<-- Compliant -->`
`<frame src="index.php?p=home" title="Main content" name="contents">` `<-- Compliant -->`
```

## 4.“html”元素应该具有语言属性

"``<html>``" element should have a language attribute

该``<html>`` 元素应该提供`lang`and/or`xml:lang`属性以识别文档的默认语言。

它使屏幕阅读器等辅助技术能够根据语言调整发音和口音，从而提供舒适的阅读体验。它还有助于盲文翻译软件，例如告诉它切换重音字符的控制代码。

标记语言的其他好处包括：

- 协助用户代理提供词典定义或帮助用户从翻译工具中受益。
- 提高[搜索引擎排名](https://blogs.bing.com/webmaster/2011/03/01/how-to-tell-bing-your-websites-country-and-language/)。

`lang`和属性都`xml:lang`只能采用一个值。

不合规代码示例

```
`<!DOCTYPE html>`
`<html>` `<!-- Noncompliant -->`
    `<head>`
          `<title>`A page written in english`</title>`
          `<meta content="text/html; charset=utf-8" />`
    `</head>`  


    `<body>`     
    ...   
    `</body>`
`</html>`
```

合规解决方案

```
`<!DOCTYPE html>`
`<html lang="en">`
    `<head>`
          `<title>`A page written in english`</title>`
          `<meta content="text/html; charset=utf-8" />`
    `</head>`  


    `<body>`     
    ...   
    `</body>`
`</html>`
`<!DOCTYPE html>`
`<html lang="en" xml:lang="en">`
    `<head>`
          `<title>`A page written in english`</title>`
          `<meta content="text/html; charset=utf-8" />`
    `</head>`  


    `<body>`     
    ...   
    `</body>`
`</html>`
```

## 5.“`<li>`”和“`<dt>`”项目标签应位于“`<ul>`”、“`<ol>`”或“`<dl>`”容器标签中

"`<li>`" and "`<dt>`" item tags should be in "`<ul>`", "`<ol>`" or "`<dl>`" container tags

在或 之外使用``<li>``或项目标签是没有意义的，并且表示存在错误。``<dt>````<ul>````<ol>````<dl>``

不合规代码示例

```
`<li>`Apple`</li>`          `<!-- Noncompliant -->`
`<li>`Strawberry`</li>`     `<!-- Noncompliant -->`

`<li>`Apple`</li>`          `<!-- Noncompliant -->`
`<li>`Strawberry`</li>`     `<!-- Noncompliant -->`

`<dt>`Apple`</dt>`          `<!-- Noncompliant -->`
`<dt>`Strawberry`</dt>`     `<!-- Noncompliant -->`
```

合规解决方案

```
`<ul>`
  `<li>`Apple`</li>`
  `<li>`Strawberry`</li>`
`</ul>`

`<ol>`
  `<li>`Apple`</li>`
  `<li>`Strawberry`</li>`
`</ol>`

`<dl>`
  `<dt>`Apple`</dt>`
  `<dt>`Strawberry`</dt>`
`</dl>`
```

## 6.“`<table>`”标签应该有描述

"`<table>`" tags should have a description

为了让视障用户能够轻松访问，表格在访问数据之前提供其内容的描述非常重要。

最简单的方法，也是[WCAG2 推荐的](https://www.w3.org/TR/WCAG20-TECHS/H39)``<caption>``方法，是在 中添加一个 元素``<table>``。

此规则接受的其他技术包括：

- [`aria-label`](https://www.w3.org/TR/wai-aria/#aria-label)通过或[`aria-labelledby`](https://www.w3.org/TR/wai-aria/#aria-labelledby)属性添加简洁的描述``<table>``。
- [`aria-describedby`](https://www.w3.org/TR/wai-aria/#aria-describedby) 引用具有属性的描述元素``<table>``。
- 嵌入``<table>``其中的 a ，``<figure>``其中还包含 a ``<figcaption>``。
- `summary`向标签添加属性``<table>``。但请注意，此属性在 HTML5 中已被弃用。

请参阅 [W3C WAI Web 可访问性教程](https://www.w3.org/WAI/tutorials/tables/tips/) 以了解更多信息。

<table>当既没有前面提到的描述机制时，这条规则就会引发问题。

不合规代码示例

```
`<table>` `<!-- Noncompliant -->`
  ...
`<table>`
```

合规解决方案

Adding a ``<caption>`` element.

```
`<table>`
  `<caption>`New York City Marathon Results 2013`</caption>`
  ...
`</table>`
```

Adding an `aria-describedby` attribute.

```
`<p id="mydesc">`New York City Marathon Results 2013`</p>`
`<table aria-describedby="mydesc">`
  ...
`</table>`
```

Embedding the table in a ``<figure>`` which also contains a ``<figcaption>``.

```
`<figure>`
  `<figcaption>`New York City Marathon Results 2013`</figcaption>`
  `<table>`
    ...
  `</table>`
`</figure>`
```

Adding a `summary` attribute. However note that this attribute has been deprecated in HTML5.

```
`<table summary="New York City Marathon Results 2013">`
  ...
`</table>`
```

## 7.“`<th>`”标签应该具有“id”或“scope”属性

"`<th>`" tags should have "id" or "scope" attributes

<table>将标题（即<th>元素）与其单元格关联起来，<td>可使屏幕阅读器在数据之前读出标题。这大大提高了表格对视障用户的可访问性。

有两种方法可以实现此目的：
scope向标题添加属性`<th>`。向标题添加一个id属性并向每个 元素添加一个属性。`<th>`headers`<td>`

建议尽可能scope为标题添加属性。仅当无法将单元格与其标题关联 时才使用 和。这种情况发生在非常复杂的表格中，这些表格的标题将数据拆分为多个子表。有关更多信息，请参阅W3C WAI Web 可访问性教程 。`<th>``<th id="...">``<td headers="...">``<th scope="...">`

请注意，复杂的表格通常可以拆分为多个较小的表格，从而改善用户体验。

`<th>`当元素未设置id任何属性时，此规则会引发问题scope。

不合规代码示例

```
`<table border="1">`
  `<caption>`Contact Information`</caption>`
  `<tr>`
    `<td>``</td>`
    `<th>`Name`</th>`                                          `<!-- Non-Compliant -->`
    `<th>`Phone#`</th>`                                        `<!-- Non-Compliant -->`
    `<th>`City`</th>`                                          `<!-- Non-Compliant -->`
  `</tr>`
  `<tr>`
    `<td>`1.`</td>`
    `<th>`Joel Garner`</th>`                                   `<!-- Non-Compliant -->`
    `<td>`412-212-5421`</td>`
    `<td>`Pittsburgh`</td>`
  `</tr>`
  `<tr>`
    `<td>`2.`</td>`
    `<th>`Clive Lloyd`</th>`                                   `<!-- Non-Compliant -->`
    `<td>`410-306-1420`</td>`
    `<td>`Baltimore`</td>`
  `</tr>`
`</table>`
```

合规解决方案

```
`<table border="1">`
  `<caption>`Contact Information`</caption>`
  `<tr>`
    `<td>``</td>`
    `<th scope="col">`Name`</th>`                              `<!-- Compliant -->`
    `<th scope="col">`Phone#`</th>`                            `<!-- Compliant -->`
    `<th scope="col">`City`</th>`                              `<!-- Compliant -->`
  `</tr>`
  `<tr>`
    `<td>`1.`</td>`
    `<th scope="row">`Joel Garner`</th>`                       `<!-- Compliant -->`
    `<td>`412-212-5421`</td>`
    `<td>`Pittsburgh`</td>`
  `</tr>`
  `<tr>`
    `<td>`2.`</td>`
    `<th scope="row">`Clive Lloyd`</th>`                       `<!-- Compliant -->`
    `<td>`410-306-1420`</td>`
    `<td>`Baltimore`</td>`
  `</tr>`
`</table>`
```

or:

```
`<table border="1">`
  `<caption>`Contact Information`</caption>`
  `<tr>`
    `<td>``</td>`
    `<th id="name">`Name`</th>`                                `<!-- Compliant -->`
    `<th id="phone">`Phone#`</th>`                             `<!-- Compliant -->`
    `<th id="city">`City`</th>`                                `<!-- Compliant -->`
  `</tr>`
  `<tr>`
    `<td>`1.`</td>`
    `<th id="person1" headers="name">`Joel Garner`</th>`       `<!-- Compliant -->`
    `<td headers="phone person1">`412-212-5421`</td>`
    `<td headers="city person1">`Pittsburgh`</td>`
  `</tr>`
  `<tr>`
    `<td>`2.`</td>`
    `<th id="person2" headers="name">`Clive Lloyd`</th>`       `<!-- Compliant -->`
    `<td headers="phone person2">`410-306-1420`</td>`
    `<td headers="city person2">`Baltimore`</td>`
  `</tr>`
`</table>`
```

例外

此规则不适用于简单表格。

如果表头全部位于第一行或全部位于第一列，则认为该表是表格。这两个条件不能同时适用。

简单表格示例：

```
`<table border="1">`
    `<caption>`Simple Table 1`</caption>`
    `<tr>`
        `<th>`Name`</th>`
        `<th>`Surname`</th>`
    `</tr>`
    `<tr>`
        `<td>`John`</td>`
        `<td>`Doe`</td>`
    `</tr>`
`</table>`
`<table border="1">`
    `<caption>`Simple Table 2`</caption>`
    `<tr>`
        `<th>`Name`</th>`
        `<td>`John`</td>`
    `</tr>`
    `<tr>`
        `<th>`Surname`</th>`
        `<td>`Doe`</td>`
    `</tr>`
`</table>`
```

## 8.“`<title>`” 应该出现在所有页面中

"`<title>`" should be present in all pages

标题很重要，因为它们会显示在搜索引擎结果以及浏览器的工具栏中。

此规则验证标签``<head>``是否包含``<title>``一，以及``<html>``标签是否包含 ``<head>``

不合规代码示例

```
`<html>`         `<!-- Non-Compliant -->`

`<body>`
...
`</body>`

`</html>`
```

合规解决方案

```
`<html>`         `<!-- Compliant -->`

`<head>`
`<title>`Some relevant title`</title>`
`</head>`

`<body>`
...
`</body>`

`</html>`
```

## 9.`<script>`...`</script>` 元素不应嵌套

`<script>`...`</script>` elements should not be nested

当解析脚本节点时，浏览器将其内容视为纯文本，并在找到第一个结束 ``</script>``字符序列时立即完成解析。

因此，嵌套脚本节点是不可能的，因为``<script>``沿途找到的所有开始标签都会被忽略。

Web 浏览器不支持嵌套``<script>`...`</script>``元素。但在这种情况下不会出错，浏览器会在途中发现``<script>``结束标记时立即关闭第一个遇到的标记``</script>``。因此，很有可能向最终用户显示完全出乎意料的内容。

不合规代码示例

```
`<script type="text/template">`
  `<div>`
    Hello!
  `</div>`
  `<script type="text/javascript">`  `<!-- Noncompliant -->`
    alert("Hi!");
  `</script>`
`</script>`
```

合规解决方案

```
`<script type="text/javascript">`
  alert("Hi!");
`</script>`

`<script type="text/template">`
  `<div>`
    Hello!
  `</div>`
`</script>`
```

## 10.不应使用 HTML5 中已弃用的元素

随着 HTML5 的出现，许多旧元素已被弃用。为了确保最佳用户体验，不应使用已弃用的元素。此规则检查以下已弃用的元素：

Elements deprecated in HTML5 should not be used

|                             元素                             |                补救措施                |
| :----------------------------------------------------------: | :------------------------------------: |
| `basefont`，，，，，，，，，，`big``blink``center``font``marquee``multicol``nobr``spacer``tt` |                使用 CSS                |
|                          `acronym`                           |               使用`abbr`               |
|                           `applet`                           |         使用`embed`或`object`          |
|                          `bgsound`                           |              使用`audio`               |
|               `frame`，，`frameset``noframes`                |         重新构建页面以删除框架         |
|                          `isindex`                           |              使用表单控件              |
|                            `dir`                             |                使用`ul`                |
|                           `hgroup`                           |          使用`header`或`div`           |
|                          `listing`                           |           使用`pre`和`code`            |
|                           `nextid`                           |               使用 GUID                |
|                          `noembed`                           |    当需要回退`object`时使用`embed`     |
|                         `plaintext`                          |       使用“text/plain” MIME 类型       |
|                           `strike`                           |             使用`del`或`s`             |
|                            `xmp`                             | 使用`pre`或`code`，并转义“`<”和“&”字符 |

## 11.Flash 动画应使用“`<object>`”和“`<embed>`”嵌入

Flash animations should be embedded using both "`<object>`" and "`<embed>`"

此``<object>``标签适用于 Windows 平台上的 Internet Explorer 3.0 或更高版本，或任何支持使用 Flash ActiveX 控件的浏览器。此``<embed>``标签适用于 Netscape Navigator 2.0 或更高版本，或支持使用 Netscape 兼容插件版 Flash Player 的浏览器。

当启用 ActiveX 的浏览器加载 HTML 页面时，它会读取标签上设置的值``<object>``并忽略该 ``<embed>``标签。当使用 Flash 插件的浏览器加载 HTML 页面时，它们会读取标签上设置的值``<embed>`` 并忽略该``<object>``标签。

不合规代码示例

```
`<object classid="clsid:d27cdb6e-ae6d-11cf-96b8-444553540000" width="100" height="100">`      `<!-- Non-Compliant -->`
  `<param name="movie" value="movie_name.swf" />`
`</object>`

`<embed src="movie_name.swf"                                                                 `<!-- Non-Compliant -->`
       width="550"
       height="400"
       type="application/x-shockwave-flash"
       pluginspage="http://www.macromedia.com/go/getflashplayer" />`
```

合规解决方案

```
`<object classid="clsid:d27cdb6e-ae6d-11cf-96b8-444553540000" width="100" height="100">`      `<!-- Compliant -->`
  `<param name="movie" value="movie_name.swf" />`
  `<embed src="movie_name.swf"                                                               `<!-- Compliant -->`
       width="550"
       height="400"
       type="application/x-shockwave-flash"
       pluginspage="http://www.macromedia.com/go/getflashplayer" />`
`</object>`
```

## 12.不应使用服务器端图像映射（“ismap”属性）

Server-side image maps ("ismap" attribute) should not be used

`ismap`标签中的属性创建`img`服务器端图像地图：浏览器将点击点的坐标发送到服务器。

对于任何不会使用鼠标的人来说，这种导航形式是无法实现的，因为光标在图像上的位置决定了操作。

另一方面，使用该`usemap`属性的客户端图像地图允许每个可点击区域指定替代文本，从而方便盲人使用。

此外，从关注点分离的角度来看，将像素映射到链接的任务留给客户端肯定更好。

不合规代码示例

```
`<a href="click_on_world_map.php" target="_self">`
  `<img src="world_map.png" ismap>`              `<!-- Noncompliant -->`
`</a>`
```

合规解决方案

```
`<img src="world_map.png" usemap="#world_map">`

`<map name="world_map">`
  `<area shape="rect" coords="0,0,10,10" href="france.html" alt="France">`
  `<area shape="circle" coords="20,20,10" href="spain.html" alt="Spain">`
  `<area shape="circle" coords="30,30,8" href="england.html" alt="England">`
  `<!-- ... -->`
`</map>`
```

## 13.表格单元格应引用其标题

Table cells should reference their headers

如果``<td>``单元格具有`headers`属性，则它应该仅引用同一列和行中的标题的 ID。

请注意，通常最好使用标题`scope`的属性``<th>``而不是`headers`属性。 `headers`属性要求您列出每个相应的``<th>``标题`id`，这容易出错并使代码更难维护。 有关更多信息，请参阅[W3C WAI Web 可访问性教程。](https://www.w3.org/WAI/tutorials/tables/tips/)

如果您的表太复杂，最好将其拆分成多个小表，因为这样可以提高可读性和可维护性。

`headers`当单元格的属性``<td>``包含不属于同一行或列的标题的 ID时，此规则会引发问题。

不合规代码示例

```
`<table border="1">`
`<caption>`
    Rental price
`</caption>`
`<thead>`
    `<tr>`
        `<td>``</td>`
        `<th id="small" scope="col">`
            Small car
        `</th>`
        `<th id="big" scope="col">`
            Big Car
        `</th>`
    `</tr>`
`</thead>`
`<tbody>`
    `<tr>`
        `<th id="paris" class="span" colspan="3" scope="colgroup">`
            Paris
        `</th>`
        `</tr>`
        `<tr>`
        `<th headers="paris" id="day1">`
            1 day
        `</th>`
        `<td headers="paris day1 big">` `<!-- Noncompliant, referencing the column "big" instead of "small" -->`
            11 euros
        `</td>`
        `<td headers="berlin day1 big">` `<!-- Noncompliant, there is no header with id "berlin" -->`
            50 euros
        `</td>`
        `</tr>`
    `</tr>`
`</tbody>`
`</table>`
```

例外

`headers`如果属性包含以下字符，则不会引发任何问题：{}()[]$。这可以避免对来自 Javascript 框架（例如 Angular）的变量产生误报。

## 14.表格应该有标题

Tables should have headers

使用``<th>``标题在用户浏览表格时提供一些背景信息。如果没有标题，用户很快就会迷失在数据流中。

``<td>`` 标题应使用属性`scope`或 `headers`和属性与相应单元格正确关联`id`。 有关更多信息，请参阅[W3C WAI Web 可访问性教程。](https://www.w3.org/WAI/tutorials/tables/tips/)

<table>每当 a不包含任何 元素时，此规则就会引发问题<th>

不合规代码示例

```
`<table>` `<!-- Noncompliant -->`
  `<tr>`
    `<td>`Name`</td>`
    `<td>`Age`</td>`
  `</tr>`
  `<tr>`
    `<td>`John Doe`</td>`
    `<td>`24`</td>`
  `</tr>`
  `<tr>`
    `<td>`Alice Doe`</td>`
    `<td>`54`</td>`
  `</tr>`
`</table>`
```

合规解决方案

```
`<table>`
  `<tr>`
    `<th scope="col">`Name`</th>`
    `<th scope="col">`Age`</th>`
  `</tr>`
  `<tr>`
    `<td>`John Doe`</td>`
    `<td>`24`</td>`
  `</tr>`
  `<tr>`
    `<td>`Alice Doe`</td>`
    `<td>`54`</td>`
  `</tr>`
`</table>`
```

例外

用于布局目的的 `<table>` 不会引发任何问题，即当它包含`role`设置为 `"presentation"`或 的属性时`"none"`。请注意，[使用  进行布局是一种不好的做法](https://www.w3schools.com/html/html_layout.asp)。

`aria-hidden`如果 `<table>` 包含设置为 的属性，则不会引发任何问题`"true"`。

## 15.用于布局的表格不应包含语义标记

Tables used for layout should not include semantic markup

用于布局的表格不应包含语义标记（例如``<th>``元素），因为这会使辅助技术产生混淆。这些信息最多会被屏幕阅读器忽略，从而降低代码的可维护性。然而，这也会使一些屏幕阅读器产生混淆，并降低网页的可访问性。

<table>当元素包含 role设置为 "presentation"或"none"还包含以下任何一项的属性时，此规则会引发问题：

- 一个``<caption>``元素
- 一个``<th>``元素
- 非空`summary`属性
- ``<td>``具有`headers`或`scope`属性的元素

不合规代码示例

```
`<table role="presentation" summary="bla">` `<!-- Noncompliant -->`
  `<caption>`People`</caption>` `<!-- Noncompliant -->`
  `<tr>`
    `<td>``</td>`
    `<th>`Name`</th>` `<!-- Noncompliant -->`
    `<th id="myid1">`Age`</th>` `<!-- Noncompliant -->`
  `</tr>`
  `<tr>`
    `<td scope="row">`1`</td>` `<!-- Noncompliant -->`
    `<td>`John Doe`</td>`
    `<td>`24`</td>`
  `</tr>`
  `<tr>`
    `<td id="myid2">`2`</td>`
    `<td headers="myid1 myid2">`Alice Doe`</td>` `<!-- Noncompliant -->`
    `<td>`54`</td>`
  `</tr>`
`</table>`
```