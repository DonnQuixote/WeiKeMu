# 一、bug

## 1.“delete” 只能用于对象属性

"delete" should be used only with object properties

该运算符的语义`delete`有点棘手，它只能可靠地用于从对象中删除属性。将任何其他内容传递给它，您可能会或可能不会得到所需的结果。

不合规代码示例

```
var x  = 1;
delete x;       // Noncompliant

function foo(){
..
}

delete foo;  // Noncompliant
```

合规解决方案

```
var obj = {
  x:1,
  foo: function(){
  ...
  }
};
delete obj.x;
delete obj.foo;
```

## 2.“in” 不应与原始类型一起使用

"in" should not be used with primitive types

该`in`运算符测试指定的属性是否在指定的对象中。

如果右操作数是原始类型（即不是对象），则`in`运算符将引发`TypeError`。

不合规代码示例

```
var x = "Foo";
"length" in x; // Noncompliant: TypeError
0 in x;        // Noncompliant: TypeError
```

合规解决方案

```
var x = new String("Foo");
"length" in x;    // true
0 in x;           // true
"foobar" in x;    // false
```

## 3.比较时不应使用“NaN”

"NaN" should not be used in comparisons

`NaN`不等于任何东西，甚至不等于它本身。测试相等或不相等`NaN`会产生可预测的结果，但可能不是您想要的结果。

相反，自 ES2015 以来，判断变量是否等于 的最佳方法`NaN`是使用`Number.isNaN()`，或者（可能违反直觉）将其与自身进行比较。因为`NaN !== NaN`，当 时`a !== a`，您知道它一定等于`NaN`。

不合规代码示例

```
var a = NaN;

if (a === NaN) { // 不符合；始终为 false
  console.log("a 不是数字"); // 这是死代码
}
if (a !== NaN) { // 不符合要求；始终为真
  console.log("a is not NaN"); // 这个语句不一定正确
}
```

合规解决方案

```
if (Number.isNaN(a)) {
  console.log("a is not a number");
}
if (!Number.isNaN(a)) {
  console.log("a is not NaN");
}
```

## 4.“new”运算符应该与函数一起使用

该`new`关键字只应与定义构造函数的对象一起使用。如果将其与其他任何对象一起使用，您将得到一个， `TypeError`因为没有构造函数可供该`new`关键字调用。

"new" operators should be used with functions

不合规代码示例

```
function MyClass() {
  this.foo = 'bar';
}

var someClass = 1;

var obj1 = new someClass;    // Noncompliant;
var obj2 = new MyClass();    // Noncompliant if considerJSDoc parameter set to true. Compliant when considerJSDoc=false
```

合规解决方案

```
/**
 * @constructor
 */
function MyClass() {
  this.foo = 'bar';
}

var someClass = function(){
  this.prop = 1;
}

var obj1 = new someClass;  // Compliant
var obj2 = new MyClass();  // Compliant regardless of considerJSDoc value
```

## 5.应适当调用“super()”

"super()" should be invoked appropriately

有必须调用的情况，也有不可以调用的`super()`情况。`super()`

基本规则是：非派生类中的构造函数不能调用`super()`；派生类中的构造函数必须调用 `super()`。

此外：

- `super()`必须在使用`this`和关键字之前调用。`super`
- `super()`必须使用与基类构造函数相同数量的参数来调用。
- `super()`只能在构造函数中调用 - 不能在任何其他方法中调用。
- `super()`不能在同一个构造函数中被调用多次。

已知限制

- 假阴性：如果基类未在与当前类相同的文件中定义，则不会引发某些问题。

不合规代码示例

```
class Dog extends Animal {
  constructor(name) {
    super();
    this.name = name;
    super();         // Noncompliant
    super.doSomething();
  }
}
```

合规解决方案

```
class Dog extends Animal {
  constructor(name) {
    super();
    this.name = name;
    super.doSomething();
  }
}
```

## 6.“Symbol” 不应用作构造函数

"Symbol" should not be used as a constructor

`Symbol`是ECMAScript2015中引入的原始类型，其实例主要作为唯一属性键。

仅能通过使用`Symbol`作为函数来创建实例。与运算符`Symbol`一起使用`new`将引发`TypeError`。

不合规代码示例

```
const sym = new Symbol("foo"); // 不合规
```

合规解决方案

```
const sym = Symbol(“foo”);
```

## 7.“typeof”表达式应该只与有效值进行比较

"typeof" expressions should only be compared to valid values

该`typeof`运算符返回一个字符串，指示其参数的类型，并且返回的值集是有限的：

- “不明确的”
- “布尔值”
- “数字”
- “细绳”
- “symbol” （自 ECMAScript 2015 起）
- “功能”
- “对象”（用于`null`和任何其他对象）
- “BigInt” （自 ECMAScript 2020 起）

将表达式与其他任何表达式进行比较`typeof`，结果是预先定义的：`false`。

不合规代码示例

```
function someFunc(x) {
  return typeof x === "Number"; // Noncompliant, function will always return 'false'
}
```

合规解决方案

```
function someFunc(x) {
  return typeof x === "number";
}
```

## 8.不应使用“with”语句

"with" statements should not be used

在 JavaScript 严格模式代码中，使用`with`关键字会产生错误。不过，这还不是 最糟糕的情况 `with`。

使用`with`允许快速访问对象的属性 - 假设它们已经设置。但是使用`with`访问对象中尚未设置的某些属性，您会突然跳出对象范围并进入全局范围，在那里创建或覆盖变量。由于 的效果`with`完全取决于传递给它的对象，`with`因此可能非常难以预测，因此永远不应使用。

不合规代码示例

```
var x = 'a';

var foo = {
  年：1
}

with (foo) { // 不合规
  y = 4; // 更新 foo.y
  x = 3; // 不添加 foo.x 属性；在外部作用域中更新 x 变量
}
print(foo.x + " " + x); // 显示：未定义 3
```

合规解决方案

```
var x = 'a';

var foo = {
  年：1
}

foo.y = 4;
foo.x = 3;

print(foo.x + " " + x); // 显示：3 a
```

## 9.“for”循环更新子句应该将计数器移向正确的方向

A "for" loop update clause should move the counter in the right direction

循环`for`的停止条件永远无法达到，例如计数器朝错误方向移动的循环，将无限运行。虽然有时需要无限循环，但惯例是将此类循环构造为`while`循环。更常见的情况是，无限`for`循环是一种错误。

不合规代码示例

```
for (var i = 0; i < strings.length; i--) { // 不合规；
  //...
}
```

合规解决方案

```
对于（var i = 0; i < strings.length; i++）{
  //...
}
```

## 10.使用“Array.prototype.sort()”时应提供比较函数

A compare function should be provided when using "Array.prototype.sort()"

无论数组中的类型如何，默认排序顺序都是按字母顺序排列，而不是按数字顺序排列。具体来说，即使数组仅包含数字，其中的所有值都将转换为字符串并按字典顺序排序，顺序如下：1、15、2、20、5。

幸运的是，该`sort`方法允许您传递可选的比较函数来指定排序顺序。当提供比较函数时，返回的顺序取决于比较函数的返回值。

不合规代码示例

```
var myarray = [80, 3, 9, 34, 23, 5, 1];

myarray.sort();
console.log(myarray); // outputs: [1, 23, 3, 34, 5, 80, 9]
```

合规解决方案

```
var myarray = [80, 3, 9, 34, 23, 5, 1];

myarray.sort((a, b) => (a - b));
console.log(myarray); // outputs: [1, 3,  5, 9, 23, 34, 80]
```

## 11.条件结构中的所有分支不应该具有完全相同的实现

```
switch`让or链中的所有分支都`if`使用相同的实现是错误的。要么是复制粘贴错误，应该执行不同的操作，要么根本就不应该有`switch`/链。`if
```

All branches in a conditional structure should not have exactly the same implementation

不合规代码示例

```
if (b == 0) {  // Noncompliant
  doOneMoreThing();
}
else {
  doOneMoreThing();
}

let a = (b == 0) ? getValue() : getValue();   // Noncompliant

switch (i) {  // Noncompliant
  case 1:
    doSomething();
    break;
  case 2:
    doSomething();
    break;
  case 3:
    doSomething();
    break;
  default:
    doSomething();
}
```

Exceptions

This rule does not apply to `if` chains without `else`-s, or to `switch`-es without `default` clauses.

```
if(b == 0) {    //no issue, this could have been done on purpose to make the code more readable
  doSomething();
} else if(b == 1) {
  doSomething();
}
```

## 12.所有代码都应该可以访问

All code should be reachable

不合规代码示例

```
function fun(a) {
  var i = 10;
  return i + a;
  i++;             // Noncompliant; this is never executed
}
```

合规解决方案

```
function fun(int a) {
  var i = 10;
  return i + a;
}
```

## 13.正则表达式中的替代不应包含空替代

Alternation in regular expressions should not contain empty alternatives

交替用于从多个可能的正则表达式中匹配单个正则表达式。如果其中一个替代项为空，它将匹配任何输入，这很可能是一个错误。

不合规代码示例

```
/Jack|Peter|/.test('John'); // 不合规 - 返回“true”
/Jack||Peter/.test('John'); // 不合规 - 返回“true”
```

合规解决方案

```
/Jack|Peter/.test('John'); // 返回 'false'
```

例外

可以使用空替换使正则表达式组成为可选项。规则不会报告此类情况。

```
/mandatory(-optional|)/.test('mandatory'); // 返回 'true'
/mandatory(-optional|)/.test('mandatory-optional'); // 返回 'true'
```

但是，如果组后有一个量词，则会报告问题，因为同时使用两者`|`并且量词是多余的。

```
/mandatory(-optional|)?/.test('mandatory'); // 不合规 - 在组内使用 `|` 并且在组中使用 `?`。
```

## 14.正则表达式中的替代项与锚点一起使用时应进行分组

Alternatives in regular expressions should be grouped when used with anchors

在正则表达式中，锚点`^`和的`$`优先级高于`|`运算符。因此，在正则表达式中，例如`^alt1|alt2|alt3$`，`alt1`将锚定在开头、`alt3`结尾，并且 `alt2`根本不会锚定。通常预期的行为是所有替代方案都锚定在两端。为了实现这一点，应在替代方案周围使用非捕获组。

如果希望每个锚点仅适用于一个替代方案，则在锚点和它们适用的部分周围添加（非捕获）组将明确哪些部分是锚定的，并避免读者误解优先级或更改它，因为他们错误地认为优先级不是预期的。

不合规代码示例

```
^a|b|c$
```

合规解决方案

```
^(?:a|b|c)$
```

或者

```
^a$|^b$|^c$
```

或者，如果您确实希望锚点仅分别应用于`a`和`c`：

```
（？：^a）|b|（？：c$）
```

## 15.不应两次给出相同的论证

Assertions should not be given twice the same argument

许多断言会比较两个对象或这些对象的属性。由于开发人员的粗心大意，两次传递相同的参数很可能是一个错误。

当对 Chai 断言给出两次相同的论据时，此规则会引发问题。

不合规代码示例

```
const assert = require('chai').assert;

describe("test the same object", function() {
    it("uses chai 'assert'", function() {
        const expected = '1'
        const actual = (1).toString()
        assert.equal(actual, actual);  // Noncompliant
    });
});
```

合规解决方案

```
const assert = require('chai').assert;

describe("test the same object", function() {
    it("uses chai 'assert'", function() {
        const expected = '1'
        const actual = (1).toString()
        assert.equal(actual, expected);
    });
});
```

## 16.不应尝试更新“const”变量

Attempts should not be made to update "const" variables

用 声明的变量`const`无法修改。遗憾的是，尝试这样做并不总是会引发错误；在非 ES2015 环境中，这种尝试可能会被忽略。

不合规代码示例

```
const pi = "yes, please";
pi = 3.14;  // Noncompliant
```

## 17.位运算符不应在布尔上下文中使用

Bitwise operators should not be used in boolean contexts

按位运算符`&`、`|`可能会被误认为是布尔运算符`&&`和`||`。

当在布尔上下文中使用`&`或时，此规则会引发问题。`|`

不合规代码示例

```
if (a & b) { ... } // Noncompliant; & used in error
```

合规解决方案

```
if (a && b) { ... }
```

例外

当文件包含其他按位运算时（，，，，，，，，，，，和或`^`与数字 文字一起使用 作为右操作数），文件中的所有问题都会被忽略，因为这证明文件中确实需要按位运算。`<<``>>>``>>``~``&=``^=``|=``<<=``>>=``>>>=``&``|`

## 18.数组方法的回调应该有返回语句

Callbacks of array methods should have return statements

JavaScript 中的数组有几种需要回调的过滤、映射或折叠方法。在这样的回调函数中没有 return 语句很可能是一个错误，因为数组的处理使用回调的返回值。如果没有 return，回调将隐式返回`undefined`，这很可能会失败。

此规则适用于数组的以下方法：

- `Array.from`
- `Array.prototype.every`
- `Array.prototype.filter`
- `Array.prototype.find`
- `Array.prototype.findIndex`
- `Array.prototype.map`
- `Array.prototype.reduce`
- `Array.prototype.reduceRight`
- `Array.prototype.some`
- `Array.prototype.sort`

不合规代码示例

```
let arr = ["a", "b", "c"];
let merged = arr.reduce(function(a, b) {
  a.concat(b);
}); // Noncompliant: No return statement, will result in TypeError
```

合规解决方案

```
let arr = ["a", "b", "c"];
let merged = arr.reduce(function(a, b) {
  return a.concat(b);
}); // merged === "abc"
```

## 19.集合元素不应无条件替换

如果某个键或索引的值被保存，然后又被无条件地覆盖，则非常可疑。此类替换很可能是错误的。

Collection elements should not be replaced unconditionally

不合规代码示例

```
 fruits[1] = "banana";
 fruits[1] = "apple";  // Noncompliant - value on index 1 is overwritten

 myMap.set("key", 1);
 myMap.set("key", 2); // Noncompliant - value for key "key" is replaced

 mySet.add(1);
 mySet.add(1); // Noncompliant - element is already in the set
```

## 20.集合大小和数组长度的比较应该有意义

Collection sizes and array length comparisons should make sense

集合的大小和数组的长度始终大于或等于零。因此，测试大小或长度是否大于或等于零是没有意义的，因为结果始终是`true`。同样，测试它是否小于零将始终返回 `false`。也许意图是检查集合或数组是否为空。

不合规代码示例

```
if (someSet.size >= 0) {...} // Noncompliant

if (someMap.size < 0) {...} // Noncompliant

const result = someArray.length >= 0;  // Noncompliant
```

合规解决方案

```
if (someSet.size > 0) {...}

if (someMap.size == 0) {...}

const result = someArray.length > 0;
```

## 21.在 switch 案例中不应使用逗号和逻辑或运算符

Comma and logical OR operators should not be used in switch cases

逗号运算符 ( `,`) 从左到右计算其操作数，并返回第二个操作数。这在某些情况下很有用，但在 中是错误的`switch` `case`。您可能认为在这种情况下可以紧凑地处理多个值，但只有逗号列表中的最后一个值会被处理。其余的将采用默认值。

类似地，逻辑或运算符（`||`）在中不起作用`switch` `case`，执行时只会考虑第一个参数。

不合规代码示例

```
switch (a) {
  case 1,2:  // Noncompliant; only 2 is ever handled by this case
    doTheThing(a);
  case 3 || 4: // Noncompliant; only '3' is handled
    doThatThing(a);
  case 5:
    doTheOtherThing(a);
  default:
    console.log('Neener, neener!');  // this happens when a==1 or a == 4
}
```

合规解决方案

```
switch (a) {
  case 1:
  case 2:
    doTheThing(a);
  case 3:
  case 4:
    doThatThing(a);
  case 5:
    doTheOtherThing(a);
  default:
    console.log('Neener, neener!');
}
```

## 例外

该`switch (true)`模式是一种常见的编程实践，用于匹配表达式而不是文字。子句中的表达式 充当保护，即，如果要在分支中继续执行，则`case`必须评估它们

```
function weekStatus (day) {
  let status;
  switch (true) {
    case (day === 'MON' || day === 'TUE' || day === 'WED' || day === 'THU' || day === 'FRI'):
      status = 'Weekday';
      break;
    case (day === 'SAT' || day === 'SUN'):
      status = 'Weekend';
      break;
  }
  return status;
}
```

## 22.JSX 表达式中的注释应该用花括号括起来

Comments inside JSX expressions should be enclosed in curly braces

JSX 是一种特殊的 JavaScript 语法，允许在使用 React 框架时轻松地将 HTML 与 JavaScript 一起编写。在 JSX 中添加注释可能比较棘手，因为 JSX 代码既不是纯 HTML 也不是 JavaScript。不允许使用 HTML 注释语法 ( `<!-- … -->`)，否则会导致解析失败。使用 JavaScript 样式注释（单行或多行）将在浏览器中创建一个额外的文本节点，这可能不是预期的。为避免这种情况，请使用花括号括起来的 JavaScript 多行注释。请注意，JavaScript 注释也可以放在属性 ( ) 旁边`<div /* comment */>`。

但是，如果有意添加文本节点，最好使用包含该注释的 JavaScript 字符串文字。

不合规代码示例

```
<div>
  // nothing here
</div>
```

合规解决方案

```
<div>
  { /* nothing here */ }
</div>
```

When text node is intentional:

```
<div>
  { '// nothing here' }
</div>
```

## 23.解构模式不应该为空

Destructuring patterns should not be empty

解构是一种从存储在（可能是嵌套的）对象和数组中的数据中提取多个值的便捷方法。但是，可以创建一个无效的空模式。当在属性名称右侧使用空花括号或方括号时，大多数情况下其意图是使用默认值。

当使用空解构模式时，此规则会引发问题

不合规代码示例

```
var {a: {}, b} = myObj; // Noncompliant
function foo({first: [], second}) { // Noncompliant
  // ...
}
```

合规解决方案

```
var {a = {}, b} = myObj;
function foo({first = [], second}) {
  // ...
}
```

## 24.不应访问或迭代空集合

Empty collections should not be accessed or iterated

当集合为空时，访问或迭代它是没有意义的。无论如何这样做肯定是一个错误；要么是意外忽略了填充，要么是开发人员不了解情况。

不合规代码示例

```
let strings = [];

if (strings.includes("foo")) {}  // Noncompliant

for (str of strings) {}  // Noncompliant
```

## 25.错误不应该被创建而不被抛出

Errors should not be created without being thrown

在没有真正抛出它的情况下创建一个新的`Error`是无用的，并且可能是由于错误造成的。

不合规代码示例

```
if (x < 0) {
  new Error("x must be nonnegative");
}
```

合规解决方案

```
if (x < 0) {
  throw new Error("x must be nonnegative");
}
```

## 26.独家测试不应该接受版本控制

Exclusive tests should not be commited to version control

测试框架（如 Mocha 和 Jest）提供了一种通过附加到测试函数来运行文件单个测试用例的方法`.only()`。这在调试特定用例时很方便。然而，在生产或开发中使用它是没有意义的，而且在这样的调试会话之后很可能被错误地遗漏了。因此，强烈建议不要将用法提交`.only()`到版本控制中

不合规代码示例

```
describe("MyClass", function () {
    it.only("should run correctly", function () {
        /*...*/
    });
});
```

合规解决方案

```
describe("MyClass", function () {
    it("should run correctly", function () {
        /*...*/
    });
});
```

## 27.函数参数名称应该是唯一的

Function argument names should be unique

函数参数应具有不同的名称，以避免出现任何歧义。事实上，如果参数具有相同的名称，则最后一个重复的参数会隐藏所有具有相同名称的先前参数（这些先前的参数仍然可通过参数[i]获得，因此它们并非完全无法访问）。

这种隐藏毫无意义，降低了可理解性和可维护性，而且显然容易出错。此外，在严格模式下，声明具有相同名称的参数会产生错误。

不合规代码示例

```
function compute(a, a, c) { // Noncompliant
}
```

合规解决方案

```
function compute(a, b, c) { // Compliant
}
```

## 28.函数调用不应该传递额外的参数

Function calls should not pass extra arguments

您可以轻松地使用比函数所需更多的参数来调用 JavaScript 函数，但是函数执行将会忽略多余的参数。

不合规代码示例

```
function say(a, b) {
  print(a + " " + b);
}

say("hello", "world", "!"); // Noncompliant; last argument is not used
```

Exceptions

No issue is reported when `arguments` is used in the body of the function being called.

```
function doSomething(a, b) {
  compute(arguments);
}

doSomething(1, 2, 3) // Compliant
```

## 29.函数参数、捕获的异常和 foreach 变量的初始值不应被忽略

Function parameters, caught exceptions and foreach variables' initial values should not be ignored

虽然从技术上来说，在函数体内对参数进行赋值是正确的，但它会降低代码的可读性，因为开发人员如果不浏览整个函数，就无法判断访问的是原始参数还是某个临时变量。此外，一些开发人员可能还希望函数参数的赋值对调用者是可见的，但事实并非如此，这种可见性的缺乏可能会让他们感到困惑。相反，所有参数、捕获的异常和 foreach 参数都应被视为常量。

不合规代码示例

```
function MyClass(name, strings) {
  name = foo;                    // Noncompliant

  for (var str of strings) {
    str = "";  // Noncompliant
  }
}
```

例外

JavaScript 中有一个常见模式，即根据其他可选参数覆盖某些参数。例如，按照惯例，回调始终在最后位置传递。如果未传递前一个位置的参数，则回调将在其位置传递。

因此，该规则会忽略语句块内的参数重新分配

```
function f(param, optionalParam, cb) {
  if (typeof optionalParam === 'function') {
    cb = optionalParam;
    optionalParam = {};
  }
}
```

## 30.生成器应该“产生”一些东西Generators should "yield" something

 Generators should "yield" something

没有语句的生成器充其量`yield`会造成混淆，最坏的情况是代码中出现错误，因为代码生成的迭代器始终为空。

不合规代码示例

```
function* myGen(a, b) {  // Noncompliant
  let answer = 0;
  answer += a * b;
}
```

合规解决方案

```
function* myGen(a, b) {
  let answer = 0;
  while (answer < 42) {
    answer += a * b;
    yield answer;
  }
}
```

## 31.Getter 和 Setter 应该访问预期的字段

Getters and setters should access the expected fields

Getter 和 Setter 提供了一种强制封装的方法，即提供`public`可控制字段访问的方法 `private`。然而，在具有多个字段的类中，使用复制和粘贴来快速创建所需的 getter 和 setter 并不罕见，这可能会导致 getter 或 setter 访问错误的字段。

在下列任一情况下，此规则都会引发问题：

- 设置器不会更新具有相应名称的字段。
- Getter 无法访问具有相应名称的字段。

不合规代码示例

```
class A {
  private _x: number = 0;
  private y: number = 0;

  public get x() {  // Noncompliant: field 'x' is not used in the return value
    return this.y;
  }

  public setX(val: number) { // Noncompliant: field 'x' is not updated
    this.y = val;
  }

  public getY() { // Noncompliant: field 'y' is not used in the return value
    return this.x;
  }
}
```

合规解决方案

```
class A {
  private _x: number = 0;
  private y: number = 0;

  public get x() {
    return this._x;
  }

  public setX(val: number) {
    this.x = val;
  }

  public getY() {
    return this.y;
  }
}
```

## 32.二元运算符的两边不应使用相同的表达式

Identical expressions should not be used on both sides of a binary operator

在二元运算符的两边使用相同的值几乎总是一个错误。对于逻辑运算符，这要么是复制/粘贴错误，因此是一个错误，要么就是浪费代码，应该简化。对于位运算符和大多数二元数学运算符，在运算符的两边使用相同的值会产生可预测的结果，应该简化。

不合规代码示例

```
if (a == b && a == b) { // if the first one is true, the second one is too
  doX();
}
if (a > a) { // always false
  doW();
}

var j = 5 / 5; //always 1
var k = 5 - 5; //always 0
```

例外

对一个变量进行自身测试的特定情况是一种有效测试`NaN`，因此可以被忽略。

类似地，将 1 左移到 1 在构建位掩码时很常见，因此会被忽略。

此外，逗号运算符`,`和`instanceof`运算符也被忽略，因为存在有效用法的用例。

```
if (f !== f) { // test for NaN value
  console.log("f is NaN");
}

var i = 1 << 1; // Compliant
var j = a << a; // Noncompliant
```

## 33.跳转语句不应该出现在“finally”块中

Jump statements should not occur in "finally" blocks

块的目的`finally`是确保清理对象（例如关闭文件），在任何情况下，它都在`try`和 块之后执行。在块中抛出或异常会抑制在或块中抛出的任何未处理异常的传播，或者覆盖返回值。`catch``return``finally``try``catch`

此规则将报告块中所有跳转语句（`return`、、和）的使用情况。即使可以保证或块中不会发生未处理的异常`break`，也不建议在内部使用任何跳转语句，以便将那里的逻辑限制在“清理”范围内。`throw``continue``finally``try``catch``finally`

不合规代码示例

```
async function foo() {
    let result, connection;
    try {
        connection = await connect();
        result = connection.send(1);
    } catch(err) {
        console.error(err.message); // if this line throws, this exception will not be propagated
    } finally {
        connection.close();
        return result;              // Noncompliant
    }
}
```

合规解决方案

```
async function foo() {
    let result, connection;
    try {
        connection = await connect();
        result = connection.send(1);
    } catch(err) {
        console.error(err.message);
    } finally {
        connection.close();
    }
    return result;
}
```

## 34.循环不应该是无限的

Loops should not be infinite

无限循环是指程序运行时永远不会结束的循环，也就是说，您必须终止程序才能退出循环。无论是通过满足循环的结束条件还是通过`break`，每个循环都应该有一个结束条件。

已知限制

- 误报：何时`yield`使用 -[问题 #674](https://github.com/SonarSource/SonarJS/issues/674)。
- 误报：当循环内调用的函数引发异常时。
- 假阴性：当循环条件基于数组或对象的元素时。

不合规代码示例

```
for (;;) {  // Noncompliant; end condition omitted
  // ...
}

var j = 0;
while (true) { // Noncompliant; constant end condition
  j++;
}

var k;
var b = true;
while (b) { // Noncompliant; constant end condition
  k++;
}
```

合规解决方案

```
while (true) { // break will potentially allow leaving the loop
  if (someCondition) {
    break;
  }
}

var k;
var b = true;
while (b) {
  k++;
  b = k < 10;
}

outer:
while(true) {
  while(true) {
    break outer;
  }
}
```

## 35.最多只有一次迭代的循环应该重构

Loops with at most one iteration should be refactored

最多迭代一次的循环相当于使用语句`if`有条件地执行一段代码。没有开发人员会期望找到这样的循环语句用法。如果作者的初衷真的是有条件地执行一段代码，那么 `if`应该使用语句。

最糟糕的是，这不是作者的初衷，因此应该修复循环主体，以更合适的方式使用嵌套的`return`、 `break`或语句。`throw`

不合规代码示例

```
for (let i = 0; i < 10; i++) { // noncompliant, loop only executes once
  console.log("i is " + i);
  break;
}
...
for (let i = 0; i < 10; i++) { // noncompliant, loop only executes once
  if (i == x) {
    break;
  } else {
    console.log("i is " + i);
    return;
  }
}
```

合规解决方案

```
for (let i = 0; i < 10; i++) {
  console.log("i is " + i);
}
...
for (let i = 0; i < 10; i++) {
  if (i == x) {
    break;
  } else {
    console.log("i is " + i);
  }
}
```

## 36.应将 Mocha 超时设置为“0”以禁用它。

Mocha timeout should be disabled by setting it to "0".

从 Mocha v3.0.0 开始，`this.timeout(X)`使用`X`大于最大[延迟值](https://developer.mozilla.org/en-US/docs/Web/API/WindowOrWorkerGlobalScope/setTimeout#Maximum_delay_value) （2,147,483,647 毫秒）的调用[将导致超时被禁用](https://mochajs.org/#hook-level)。这可能不是开发人员的本意。如果目标确实是禁用超时，`this.timeout(0)`则应改用。

不合规代码示例

```
describe("testing this.timeout", function() {
  it("unexpectedly disables the timeout", function(done) {
    this.timeout(2147483648); // Noncompliant
  });
});
```

合规解决方案

```
describe("testing this.timeout", function() {
  it("doesn't disable the timeout", function(done) {
    this.timeout(1000);
  });
});
```

或者如果你想禁用超时

```
describe("testing this.timeout", function() {
  it("disables the timeout as expected", function(done) {
    this.timeout(0);
  });
});
```

## 37.非空语句应该改变控制流或至少有一个副作用

Non-empty statements should change control flow or have at least one side-effect

任何没有副作用并且不会导致控制流改变的语句（空语句除外，空语句意味着仅包含分号的语句）通常会指示编程错误，因此应该重构。

不合规代码示例

```
a == 1; // Noncompliant; was assignment intended?
var msg = "Hello, "
  "World!"; // Noncompliant; have we forgotten '+' operator on previous line?
```

## 38.不应使用不存在的运算符“=+”、“=-”和“=！”

Non-existent operators '=+', '=-' and '=!' should not be used

使用运算符对（`=+`，`=-`或`=!`）来代替单个运算符（`+=`， `-=`或`!=`），可以编译并运行，但不会产生预期的结果。

`=+`当使用、`=-`和`=!`两个运算符之间没有任何空格并且其后至少有一个空格时，此规则会引发一个问题。

不合规代码示例

```
let target =-5;
let num = 3;

target =- num;  // Noncompliant; target = -3. Is that really what's meant?
target =+ num; // Noncompliant; target = 3
```

合规解决方案

```
let target = -5;
let num = 3;

target = -num;  // Compliant; intent to assign inverse value of num is clear
target += num;
```

## 39.不应创建未使用就立即丢弃的对象

Objects should not be created to be dropped immediately without being used

创建一个新对象却不做任何事情是没有道理的。大多数情况下，这是由于缺少一段代码，因此可能会导致生产中出现意外行为。

如果这是由于构造函数具有副作用而故意这样做的，那么应该将该副作用代码移至单独的方法中并直接调用。

不合规代码示例

```
new MyConstructor(); // Non-Compliant
```

合规解决方案

```
var something = new MyConstructor();  // Compliant
```

例外

立即删除`try`语句中的新对象，并被忽略。

```
try {
  new MyConstructor();
} catch (e) {
  /* ... */
}
```

## 40.承诺拒绝不应该被“try”块捕获

Promise rejections should not be caught by 'try' block

由于执行的异步性， promise 抛出的异常（包括`reject`）不会被嵌套块捕获。相反，请使用方法或将其包装在表达式中。`try``catch``Promise``await`

此规则报告的`try-catch`语句不包含任何其他内容，但包含对返回 a 的函数的调用`Promise`（因此，它不太可能`catch`捕获除了`Promise`拒绝之外的其他内容）。

不合规代码示例

```
function runPromise() {
  return Promise.reject("rejection reason");
}

function foo() {
  try { // Noncompliant, the catch clause of the 'try' will not be executed for the code inside promise
    runPromise();
  } catch (e) {
    console.log("Failed to run promise", e);
  }
}
```

合规解决方案

```
function foo() {
  runPromise().catch(e => console.log("Failed to run promise", e));
}

// or
async function foo() {
  try {
    await runPromise();
  } catch (e) {
    console.log("Failed to run promise", e);
  }
}
```

## 41.不应访问具有“null”或“undefined”值的变量的属性

Properties of variables with "null" or "undefined" values should not be accessed

当变量被赋予`undefined`或`null`值时，它没有属性。无论如何尝试访问此类变量的属性都会导致错误`TypeError`，如果错误未被块捕获，则会导致脚本突然终止。但最好完全避免这种情况，`catch` 而不是-ing 这种情况。`catch`

不合规代码示例

```
if (x === undefined) {
  console.log(x.bar); // Noncompliant; TypeError will be thrown
}
```

## 42.属性名称不应该在类或对象字面量中重复

Property names should not be duplicated within a class or object literal

JavaScript 允许类和对象字面量中的属性名称重复，但只有重复名称的最后一个实例才能确定将为其使用的实际值。因此，更改重复名称的其他实例的值将不起作用，并且可能会导致误解和错误。

定义`class`重复的`constructor`将会产生错误。

在 ECMAScript 2015 之前，使用重复的名称将在 JavaScript 严格模式代码中产生错误。

此规则还将报告 JSX 中的重复属性。

不合规代码示例

```
let data = {
  "key": "value",
  "1": "value",
  "key": "value", // Noncompliant - duplicate of "key"
  'key': "value", // Noncompliant - duplicate of "key"
  key: "value", // Noncompliant - duplicate of "key"
  \u006bey: "value", // Noncompliant - duplicate of "key"
  "\u006bey": "value", // Noncompliant - duplicate of "key"
  "\x6bey": "value", // Noncompliant - duplicate of "key"
  1: "value" // Noncompliant - duplicate of "1"
}

function MyComponent(props) {
  return <div prop={props.prop1} prop={props.prop2}> { /* Noncompliant, 'prop' is defined twice */ }
    This is my component
  </div>;
}
```

合规解决方案

```
let data = {
  "key": "value",
  "1": "value",
  "key2": "value",
  'key3': "value",
  key4: "value",
  \u006bey5: "value",
  "\u006bey6": "value",
  "\x6bey7": "value",
  1b: "value"
}

function MyComponent(props) {
  return <div prop1={props.prop1} prop2={props.prop2}>
    This is my component
  </div>;
}
```

## 43.React“render”函数应该返回一个值

React "render" function should return a value

React 组件描述了一个独立且可重复使用的 UI。要定义它，可以声明一个函数（功能组件）或一个类（类组件）。在实现类组件时，`render`需要一个方法来返回 DOM 结构，通常使用 JSX 语法。

在组件中编写 render 方法时，很容易忘记返回 JSX 内容，这意味着组件将不渲染任何内容。因此，使用`render`没有单个`return`语句的方法通常是一个错误。如果要求组件不渲染任何内容，则该方法应该返回`null`。

不合规代码示例

```
const React = require('react');
class App extends React.Component {
  render() {
    <div>Contents</div>;
  }
}
```

合规解决方案

```
const React = require('react');
class App extends React.Component {
  render() {
    return <div>Contents</div>;
  }
}
```

## 44.React 组件不应该渲染非布尔条件值

React components should not render non-boolean condition values

可以使用逻辑 AND ( `&&`) 运算符在 React 中进行条件渲染（又称为短路求值）。如果是，`myCondition && <MyElement />`则返回，否则 返回。由于 React 将布尔值渲染为空，因此当条件为 时，不会按预期渲染任何内容。但是，如果条件具有非布尔值，其求值为（例如），则该值将泄漏到渲染结果中。`<MyElement />``myCondition``true``false``false``false``0`

当条件具有类型`number`或时，此规则将进行报告`bigint`。

如果使用 React Native，该类型`string`也会引发错误，因为如果您渲染`0`、 `''`或 ，您的渲染方法将会崩溃`NaN`。

请注意，除了短路评估之外，为了实现条件渲染，可以使用三元运算符（`myCondition ? <MyElement /> : null`），由于两个返回值都是显式的，因此在这种情况下不太容易出错。

不合规代码示例

```
function Profile(props) {
  return <div>
    <h1>{ props.username }</h1>
    { props.orders && <Orders /> } { /* Noncompliant, 0 will be rendered if no orders available */ }
  </div>
}
```

合规解决方案

```
function Profile(props) {
  return <div>
    <h1>{ props.username }</h1>
    { props.orders > 0 && <Orders /> }
  </div>;
}
```

or

```
function Profile(props) {
  return <div>
    <h1>{ props.username }</h1>
    { props.orders ? <Orders /> : null }
  </div>;
}
```

## 45.React Hooks 应该被正确调用

React Hooks should be properly called

来自 React 文档：

> 始终在 React 函数的顶层（任何提前返回之前）使用 Hooks。通过遵循此规则，您可以确保每次组件渲染时都以相同的顺序调用 Hooks。这使得 React 能够在多次调用之间正确保存 Hooks 的 `useState`状态 `useEffect`。

React 依靠 Hook 调用的顺序来了解哪个本地状态与哪个 Hook 调用匹配。这就是为什么不要在循环、条件或嵌套函数内调用 Hook 很重要。

此规则还确保仅从 React 函数组件或自定义 Hooks 调用 Hooks，以便从组件的源代码中可以清楚地看到组件的状态逻辑。

不合规代码示例

```
function Profile() {
  const [ordersCount, setOrdersCount] = useState(0);
  if (ordersCount !== 0) {
    useEffect(function() { // Noncompliant, this Hook is called conditionally
      localStorage.setItem('ordersData', ordersCount);
    });
  }

  return <div>{ getName() }</div>
}

function getName() {
  const [name] = useState('John'); // Noncompliant, this Hook is called from simple JavaScript function
  return name;
}
```

合规解决方案

```
function Profile() {
  const [ordersCount, setOrdersCount] = useState(0);
  useEffect(function() {
    if (ordersCount !== 0) {
      localStorage.setItem('ordersData', ordersCount);
    }
  });

  const [name] = useState('John');
  return <div>{ name }</div>
}
```

## 46.React 状态设置函数不应与其匹配的状态变量一起调用

React state setter function should not be called with its matching state variable

React 组件有一个内置`state`数据。此数据用于存储组件属性值。当`state`更改时，组件将重新渲染。对于管理函数式组件`state`，React 提供了`useState`钩子，它返回状态值和一个 setter 函数来更新其值。

当使用状态变量作为参数调用 setter 函数时，什么也不会发生。当尝试重置默认值或反转布尔值等时，可能会错误地发生这种情况。

当使用同一个 React hook 提供的状态变量调用 setter 函数时，此规则会引发问题`useState`。





```
import { useState } from "react";

function ShowLanguage() {
    const [language, setLanguage] = useState("fr-FR");
    return (
      <section>
        <h1>Your language is {language}!</h1>
        <button onClick={() => setLanguage(navigator.language)}>Detect language</button>
        <button onClick={() => setLanguage(language)}>Je préfère le Français</button>{/* Non compliant: This button does nothing */}
      </section>
    );
};
```

合规解决方案

```
import { useState } from "react";

function ShowLanguage() {
    const [language, setLanguage] = useState("fr-FR");
    return (
      <section>
        <h1>Your language is {language}!</h1>
        <button onClick={() => setLanguage(navigator.language)}>Detect language</button>
        <button onClick={() => setLanguage("fr-FR")}>Je préfère le Français</button>
      </section>
    );
};
```

## 47.React 的 useState 钩子不应该直接在渲染函数或组件主体中使用

React's useState hook should not be used directly in the render function or body of a component

React 的 useState hook setter 函数不应直接在组件主体中调用，否则会产生无限渲染循环。这可能会因失误而发生。最常见的情况是，setter 函数是从事件处理程序中调用的。

不合规代码示例

```
import { useState } from "react";

function ShowLanguage() {
    const [language, setLanguage] = useState("fr-FR");

    // Makes an infinite loop
    setLanguage(navigator.language);

    return (
      <section>
        <h1>Your language is {language}!</h1>
        <button onClick={() => setLanguage("fr-FR")}>Je préfère le Français</button>
      </section>
    );
}
```

合规解决方案

```
import { useState } from "react";

function ShowLanguage() {
    const [language, setLanguage] = useState(navigator.language);

    return (
      <section>
        <h1>Your language is {language}!</h1>
        <button onClick={() => setLanguage("fr-FR")}>Je préfère le Français</button>
      </section>
    );
}
```

## 48.正则表达式应该在语法上有效

Regular expressions should be syntactically valid

正则表达式有自己的语法，正则表达式引擎可以理解。如果正则表达式不符合该语法，则引擎将在运行时抛出异常。

为了避免语法错误，当需要逐字匹配特殊字符时，应使用反斜杠对其进行转义，并且对捕获组的引用应使用正确拼写的组名或编号。

要匹配文字字符串而不是正则表达式，应该转义所有特殊字符，或者使用不使用正则表达式的方法。

不合规代码示例

```
new RegExp("([");
str.match("([");
```

合规解决方案

```
new RegExp("\\(\\[");
str.match("\\(\\[");
str.replace("([", "{");
```

## 49.正则表达式不应包含控制字符

Regular expressions should not contain control characters

ASCII 表中低于代码 32 的条目称为控制字符或非打印字符。由于它们在 JavaScript 字符串中并不常见，因此在正则表达式中使用这些不可见字符很可能是一个错误。

不合规代码示例

```
const pattern1 = /\x1a/;
const pattern2 = new RegExp('\x1a');
```

合规解决方案

```
const pattern1 = /\x20/;
const pattern2 = new RegExp('\x20');
```

## 50.应谨慎使用带有全局标志的正则表达式 

Regular expressions with the global flag should be used with caution

启用全局标志的正则表达式可能会给不了解情况的用户带来棘手的错误，因此应谨慎使用。此类正则表达式是有状态的，也就是说，它们通过属性维护内部状态，该属性在每次调用和时`lastIndex`都会更新并用作起点，即使在测试不同的字符串时也是如此。当这些函数分别返回和时，该属性最终会被重置。`RegExp.prototype.test()``RegExp.prototype.exec()``lastIndex``false``null`

此规则在以下情况下会出现问题：

- `RegExp.prototype.test()`使用或针对不同的输入测试正则表达式`RegExp.prototype.exec()`
- 正则表达式在循环条件中定义，与`RegExp.prototype.exec()`
- 正则表达式同时打开全局`g`和粘性`y`标志

不合规代码示例

```
const datePattern = /\d{4}-\d{2}-\d{2}/g;
datePattern.test('2020-08-06');
datePattern.test('2019-10-10'); // Noncompliant: the regex will return "false" despite the date being well-formed

const str = 'foodie fooled football';
while ((result = /foo*/g.exec(str)) !== null) { // Noncompliant: a regex is defined at each iteration causing an infinite loop
  /* ... */
}

const stickyPattern = /abc/gy; // Noncompliant: a regex defined as both sticky and global ignores the global flag
stickyPattern.test(/* ... */);
```

合规解决方案

```
const datePattern = /\d{4}-\d{2}-\d{2}/;
datePattern.test('2020-08-06');
datePattern.test('2019-10-10'); // Compliant

const reg = /foo*/g;
const str = 'foodie fooled football';
while ((result = reg.exec(str)) !== null) { // Compliant
  /* ... */
}

const stickyPattern = /abc/y; // Compliant
stickyPattern.test(/* ... */);
```

## 51.相关的“if/else if”语句不应具有相同的条件

Related "if/else if" statements should not have the same condition

一连串的`if`/`else if`语句从上到下进行求值。最多只执行一个分支：第一个条件为 的分支`true`。

因此，重复条件会自动导致死代码。通常，这是由于复制/粘贴错误造成的。在最好的情况下，它只是死代码；在最坏的情况下，它是一个错误，在代码维护过程中可能会引发更多错误，并且显然它可能会导致意外行为。

不合规代码示例

```
if (param == 1)
  openWindow();
else if (param == 2)
  closeWindow();
else if (param == 1)  // Noncompliant
  moveWindowToTheBackground();
```

合规解决方案

```
if (param == 1)
  openWindow();
else if (param == 2)
  closeWindow();
else if (param == 3)
  moveWindowToTheBackground();
```

## 52.正则表达式中的重复模式不应匹配空字符串

Repeated patterns in regular expressions should not match the empty string

正则表达式不应包含其主体与空字符串匹配的重复模式。这通常表示正则表达式的某个部分是多余的，或者没有达到作者的预期。

不合规代码示例

```
/(?:)*/ // 与空正则表达式相同，“*”没有任何作用
/(?:|x)*/ // 与空正则表达式相同，替代项无效
/(?:x|)*/ // 与 'x*' 相同，空选项无效
/(?:x*|y*)*/ // 与 'x*' 相同，第一个替代方案始终匹配，y* 永远不会被尝试
/(?:x?)*/ // 与 'x*' 相同
/(?:x?)+/ // 与 'x*' 相同
```

合规解决方案

```
/x*/
```

## 53.替换字符串应引用现有的正则表达式组

Replacement strings should reference existing regular expression groups

如果 的第一个参数`String.replace`是正则表达式，则可以在替换字符串中使用特殊语法来引用捕获组。使用`$n`按编号引用组，`$<Name>`使用 按名称引用组。由于 中的替换字符串是在运行时解释的，因此没有什么可以阻止您引用不存在的组，如果索引不存在或名称错误，则生成的字符串将是错误的。此规则在用或方法`String.replace`替换时静态验证所有引用的组是否存在 。`String.replace``String.replaceAll`

不合规代码示例

```
const str = 'James Bond';
console.log(str.replace(/(\w+)\s(\w+)/, '$1, $0 $1')); // Noncompliant, index is 1-based, '$0' does not exist, prints 'James, $0 James'
console.log(str.replace(/(?<firstName>\w+)\s(?<lastName>\w+)/, '$<surname>, $<firstName> $<surname>')); // Noncompliant  '$<surname>' does not exist, prints ', James '
```

合规解决方案

```
const str = 'James Bond';
console.log(str.replace(/(\w+)\s(\w+)/, '$2, $1 $2'));
console.log(str.replace(/(?<firstName>\w+)\s(?<lastName>\w+)/, '$<lastName>, $<firstName> $<lastName>'));
```

## 54.“in” 和 “instanceof” 的结果应该被否定，而不是操作数

Results of "in" and "instanceof" should be negated rather than operands

混淆操作顺序几乎总会产生意想不到的结果。

同样，错误地使用否定也会产生不好的结果。例如，考虑`!key in dict`和之间的区别`!(key in dict)`。第一个在 中查找布尔值 ( `!key`) `dict`，另一个查找字符串并反转结果。`!obj instanceof SomeClass`有同样的问题。

`in`当或运算符的左操作数被取反时，此规则会引发问题`instanceof`。

不合规代码示例

```
if (!"prop" in myObj) {  // Noncompliant;  "in" operator is checking property "false"
  doTheThing();  // this block will be never executed
}

if (!foo instanceof MyClass) {  // Noncompliant; "!foo" returns a boolean, which is not an instance of anything
  doTheOtherThing();  // this block is never executed
}
```

合规解决方案

```
if (!("prop" in myObj)) {
  doTheThing();
}

if (!(foo instanceof MyClass)) {
  doTheOtherThing();
}
```

## 55.没有副作用的函数的返回值不应该被忽略

Return values from functions without side effects should not be ignored

当对函数的调用没有任何副作用时，如果结果被忽略，那么调用还有什么意义呢？在这种情况下，要么函数调用是无用的，应该被删除，要么源代码不会按预期运行。

为了防止产生任何误报，此规则仅在已知对象和功能的预定义列表上触发问题。

不合规代码示例

```
'hello'.lastIndexOf('e'); // 不合规
```

合规解决方案

```
let char ='hello'.lastIndexOf('e');
```

## 56.Setter 不应返回值

Setters should not return values

使用关键字声明的函数`set`将自动返回传递给它们的值。因此，任何从 setter 显式返回的值都将被忽略，并且显式返回值将导致错误。

不合规代码示例

```
var person = {
  // ...
  set name(name) {
    this.name = name;
    return 42;  // Noncompliant
  }
}
```

合规解决方案

```
var person = {
  // ...
  set name(name) {
    this.name = name;
  }
}
```

## 57.不应绑定或分配特殊标识符

Special identifiers should not be bound or assigned

JavaScript 具有特殊标识符，尽管不是保留的，但仍不应用作标识符。它们包括：

- `eval`- 将字符串评估为 JavaScript 代码
- `arguments`- 用于通过索引属性访问函数参数。
- `undefined`- 返回尚未分配的值和属性
- `NaN`- 不是数字；当数学函数失败时返回。
- `Infinity`- 当数字超出浮点数的上限时

这些字词不应被绑定或赋值，因为这样做会覆盖这些标识符的原始定义。此外，赋值或绑定其中一些名称将在 JavaScript 严格模式代码中产生错误。

不合规代码示例

```
eval = 17; // Noncompliant
arguments++; // Noncompliant
++eval; // Noncompliant
var obj = { set p(arguments) { } }; // Noncompliant
var eval; // Noncompliant
try { } catch (arguments) { } // Noncompliant
function x(eval) { } // Noncompliant
function arguments() { } // Noncompliant
var y = function eval() { }; // Noncompliant
var f = new Function("arguments", "return 17;"); // Noncompliant

function fun() {
  if (arguments.length == 0) { // Compliant
    // do something
  }
}
```

合规解决方案

```
result = 17;
args++;
++result;
var obj = { set p(arg) { } };
var result;
try { } catch (args) { }
function x(arg) { }
function args() { }
var y = function fun() { };
var f = new Function("args", "return 17;");

function fun() {
  if (arguments.length == 0) {
    // do something
  }
}
```

## 58.严格相等运算符不应与不同类型一起使用

Strict equality operators should not be used with dissimilar types

使用严格相等运算符`===`和比较不同类型`!==`将始终分别返回相同的值`false`和`true`，因为比较之前没有进行类型转换。因此，这种比较只能是错误。

不合规代码示例

```
var a = 8;
var b = "8";

if (a === b) {  // Noncompliant; always false
  // ...
}
```

合规解决方案

```
var a = 8;
var b = "8";

if (a == b) {
  // ...
}
```

or

```
var a = 8;
var b = "8";

if (a === Number(b)) {
  // ...
}
```

## 59.不应使用不返回任何内容的函数的输出

The output of functions that don't return anything should not be used

如果函数不返回任何内容，则使用其输出是没有意义的。具体来说，将其传递给另一个函数，或将其“结果”赋给变量可能是一个错误，因为此类函数返回`undefined`，这可能不是预期的结果。

不合规代码示例

```
function foo() {
  console.log("Hello, World!");
}

a = foo();
```

合规解决方案

```
function foo() {
  console.log("Hello, World!");
}

foo();
```

## 60.正则表达式字符类中应避免使用 Unicode 字素簇

Unicode Grapheme Clusters should be avoided inside regex character classes

将 Unicode[字素簇](https://unicode.org/glossary/#grapheme_cluster)（需要在多个[代码点](https://unicode.org/glossary/#code_point)中编码的字符）放置在正则表达式的字符类内时，这可能会导致意外行为。

例如，字素簇`c̈`需要两个代码点：一个用于`'c'`，后跟一个用于*变音符* 修饰符`'\u{0308}'`。如果放在字符类中，例如`[c̈]`，则正则表达式将认为字符类是枚举`[c\u{0308}]`。因此，它将匹配所有`'c'`未表示为单个代码点的*变音符*，这极不可能是预期的行为。

每次在正则表达式的字符类中使用 Unicode 字素簇时，此规则都会引发问题。

不合规代码示例

```
“cc̈d̈d”.replace(/[c̈d̈]/g, “X”); // 结果是“XXXXXX”而不是预期的“cXXd”
```

合规解决方案

```
“cc̈d̈d”.replace(/c̈|d̈/g，“X”); //结果是“cXXd”
```

## 61.值不应该无意义地增加

Values should not be uselessly incremented

一个值如果被增加或减少但却没有被存储，那么最好的情况就是浪费代码，最坏的情况就是出现错误。

不合规代码示例

```
function pickNumber() {
  let i = 0;
  i = i++; // Noncompliant; i is still zero

  return i++; // Noncompliant; 0 returned
}
```

合规解决方案

```
function pickNumber() {
  let i = 0;
  i++;

  return ++i;
}
```

## 62.变量不应该自我赋值

Variables should not be self-assigned

没有理由将变量重新赋值给自身。要么此语句是多余的，应删除，要么重新赋值是一个错误，应该将其他值或变量改为赋值。

不合规代码示例

```
function setName(name) {
    name = name;
}
```

合规解决方案

```
function setName(name) {
    this.name = name;
}
```

# 二、漏洞

## 1.在用户身份验证期间应创建一个新会话

A new session should be created during user authentication

当攻击者可以强迫合法用户使用他知道的会话 ID 时，就会发生会话固定攻击。为了避免固定攻击，最好在用户每次进行身份验证时生成一个新会话，并删除/使现有会话（攻击者可能知道的会话）无效。

不合规代码示例

For [Passport.js](http://www.passportjs.org/):

```
app.post('/login',
  passport.authenticate('local', { failureRedirect: '/login' }),
  function(req, res) {
    // Sensitive - no session.regenerate after login
    res.redirect('/');
  });
```

合规解决方案

For [Passport.js](http://www.passportjs.org/):

```
app.post('/login',
  passport.authenticate('local', { failureRedirect: '/login' }),
  function(req, res) {
    let prevSession = req.session;
    req.session.regenerate((err) => {  // Compliant
      Object.assign(req.session, prevSession);
      res.redirect('/');
    });
  });
```

## 2.管理服务访问应限制到特定的 IP 地址

Administration services access should be restricted to specific IP addresses

AWS、Azure 或 GCP 等云平台支持虚拟防火墙，可通过控制入站和出站流量来限制对服务的访问。
任何允许所有 IP 地址的流量到管理服务传统上侦听的标准网络端口（例如 SSH 的 22）的防火墙规则都可能使这些服务面临漏洞和未经授权的访问。

推荐的安全编码实践

建议将远程管理服务的访问权限限制为仅受信任的 IP 地址。实际上，受信任的 IP 地址是系统管理员或[堡垒式](https://aws.amazon.com/quickstart/architecture/linux-bastion/?nc1=h_ls) 服务器所拥有的 IP 地址。

不合规代码示例

For [aws-cdk-lib.aws_ec2.Instance](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.Instance.html) and other constructs that support a `connections` attribute:

```
import {aws_ec2 as ec2} from 'aws-cdk-lib'

const instance = new ec2.Instance(this, "default-own-security-group",{
    instanceType: nanoT2,
    machineImage: ec2.MachineImage.latestAmazonLinux(),
    vpc: vpc,
    instanceName: "test-instance"
})

instance.connections.allowFrom(
    ec2.Peer.anyIpv4(), // Noncompliant
    ec2.Port.tcp(22),
    /*description*/ "Allows SSH from all IPv4"
)
```

For [aws-cdk-lib.aws_ec2.SecurityGroup](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.SecurityGroup.html)

```
import {aws_ec2 as ec2} from 'aws-cdk-lib'

const securityGroup = new ec2.SecurityGroup(this, "custom-security-group", {
    vpc: vpc
})

securityGroup.addIngressRule(
    ec2.Peer.anyIpv4(), // Noncompliant
    ec2.Port.tcpRange(1, 1024)
)
```

For [aws-cdk-lib.aws_ec2.CfnSecurityGroup](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.CfnSecurityGroup.html)

```
import {aws_ec2 as ec2} from 'aws-cdk-lib'

new ec2.CfnSecurityGroup(
    this,
    "cfn-based-security-group", {
        groupDescription: "cfn based security group",
        groupName: "cfn-based-security-group",
        vpcId: vpc.vpcId,
        securityGroupIngress: [
            {
                ipProtocol: "6",
                cidrIp: "0.0.0.0/0", // Noncompliant
                fromPort: 22,
                toPort: 22
            }
        ]
    }
)
```

For [aws-cdk-lib.aws_ec2.CfnSecurityGroupIngress](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.CfnSecurityGroupIngress.html)

```
import {aws_ec2 as ec2} from 'aws-cdk-lib'

new ec2.CfnSecurityGroupIngress( // Noncompliant
    this,
    "ingress-all-ip-tcp-ssh", {
        ipProtocol: "tcp",
        cidrIp: "0.0.0.0/0",
        fromPort: 22,
        toPort: 22,
        groupId: securityGroup.attrGroupId
})
```

合规解决方案

For [aws-cdk-lib.aws_ec2.Instance](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.Instance.html) and other constructs that support a `connections` attribute:

```
import {aws_ec2 as ec2} from 'aws-cdk-lib'

const instance = new ec2.Instance(this, "default-own-security-group",{
    instanceType: nanoT2,
    machineImage: ec2.MachineImage.latestAmazonLinux(),
    vpc: vpc,
    instanceName: "test-instance"
})

instance.connections.allowFrom(
    ec2.Peer.ipv4("192.0.2.0/24"),
    ec2.Port.tcp(22),
    /*description*/ "Allows SSH from a trusted range"
)
```

For [aws-cdk-lib.aws_ec2.SecurityGroup](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.SecurityGroup.html)

```
import {aws_ec2 as ec2} from 'aws-cdk-lib'

const securityGroup3 = new ec2.SecurityGroup(this, "custom-security-group", {
    vpc: vpc
})

securityGroup3.addIngressRule(
    ec2.Peer.anyIpv4(),
    ec2.Port.tcpRange(1024, 1048)
)
```

For [aws-cdk-lib.aws_ec2.CfnSecurityGroup](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.CfnSecurityGroup.html)

```
import {aws_ec2 as ec2} from 'aws-cdk-lib'

new ec2.CfnSecurityGroup(
    this,
    "cfn-based-security-group", {
        groupDescription: "cfn based security group",
        groupName: "cfn-based-security-group",
        vpcId: vpc.vpcId,
        securityGroupIngress: [
            {
                ipProtocol: "6",
                cidrIp: "192.0.2.0/24", // Compliant
                fromPort: 22,
                toPort: 22
            }
        ]
    }
)
```

For [aws-cdk-lib.aws_ec2.CfnSecurityGroupIngress](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2.CfnSecurityGroupIngress.html)

```
new ec2.CfnSecurityGroupIngress(
    this,
    "ingress-all-ipv4-tcp-http", {
        ipProtocol: "6",
        cidrIp: "0.0.0.0/0",
        fromPort: 80,
        toPort: 80,
        groupId: securityGroup.attrGroupId
    }
)
```

## 3.AWS IAM 策略不应允许权限提升

AWS IAM policies should not allow privilege escalation

AWS 身份和访问管理 (IAM) 是定义对 AWS 资源的访问的服务。IAM 的核心组件之一是策略，当该策略附加到身份或资源时，会定义其权限。向身份（用户、组或角色）授予权限的策略称为基于身份的策略。它们使身份能够对资源列表执行一组预定义的操作。

这是一个策略文档的示例，它定义了一组有限的权限，授予用户管理自己的访问密钥的能力。

```
{
    “版本”：“2012-10-17”，
    “陈述”： [
        {
            “行动”： [
                “iam：创建访问密钥”，
                “iam：删除访问密钥”，
                “iam：ListAccessKeys”，
                “iam：更新访问密钥”
            ]，
            “资源”：“arn：aws：iam::245500951992：用户/${aws：用户名}”，
            "效果": "允许",
            “Sid”：“AllowManageOwnAccessKeys”
        }
    ]
}
```

特权升级通常发生在身份策略赋予身份授予比其已有特权更多的特权的能力时。以下是隐藏特权升级的另一个策略文档示例。它允许身份为帐户中的任何用户（包括具有高特权的用户）生成新的访问密钥。

```
{
    “版本”：“2012-10-17”，
    “陈述”： [
        {
            “行动”： [
                “iam：创建访问密钥”，
                “iam：删除访问密钥”，
                “iam：ListAccessKeys”，
                “iam：更新访问密钥”
            ]，
            "资源": "*",
            "效果": "允许",
            “Sid”：“AllowManageOwnAccessKeys”
        }
    ]
}
```

尽管它看起来授予了一组有限的权限，但实际上，该策略会赋予其所附加的身份最高权限。

权限提升是一个严重的问题，因为它允许恶意用户轻松地从其控制的低权限身份升级到高权限身份。

上述示例只是众多权限提升向量中的一个。以下是该规则可以检测到的向量列表：

|         向量名称          |                             概括                             |
| :-----------------------: | :----------------------------------------------------------: |
|       创建策略版本        |            创建新的 IAM 策略并将其设置为默认策略             |
|     设置默认策略版本      |             将不同的 IAM 策略版本设置为默认版本              |
|       创建AccessKey       |                  为任何用户创建新的访问密钥                  |
|     创建登录配置文件      |             使用攻击者选择的密码创建登录配置文件             |
|       更新登录资料        |               使用攻击者选择的密码更新现有密码               |
|       附加用户策略        | 将“AdministratorAccess”等宽松的 IAM 策略附加到攻击者控制的用户 |
|        附加组策略         | 将“AdministratorAccess”等宽松的 IAM 策略附加到包含攻击者控制的用户的组 |
|       附加角色策略        | 将“AdministratorAccess”之类的宽松 IAM 策略附加到攻击者控制的用户可以承担的角色 |
|       放置用户策略        |           更改攻击者控制的用户的现有内联 IAM 策略            |
|        放置组策略         |         修改攻击者控制的用户组中现有的内联 IAM 策略          |
|       放置角色策略        | 更改现有的内联 IAM 角色策略。然后，用户将假定该规则由攻击者控制 |
|      将用户添加到组       |        将攻击者控制的用户添加到具有更大权限范围的组中        |
|     更新担任角色政策      | 更新角色的“AssumeRolePolicyDocument”，以允许攻击者控制的用户承担该角色 |
|            EC2            |                 创建以高权限执行的 EC2 实例                  |
|     Lambda 创建和调用     |          创建一个以高权限执行的 Lambda 函数并调用它          |
|   Lambda 创建并添加权限   | 创建一个以高权限执行的 Lambda 函数，并授予用户或服务调用它的权限 |
| 通过外部事件触发的 Lambda |    创建一个以高权限执行的 Lambda 函数并将其链接到外部事件    |
|     更新 Lambda 代码      |             更新以高权限执行的 Lambda 函数的代码             |
|          云形成           |            创建以高权限执行的 CloudFormation 堆栈            |
|         数据管道          |                  创建一个以高权限执行的管道                  |
|       胶水开发端点        |               创建以高权限执行的 Glue 开发端点               |
|    更新 Glue Dev 端点     |                更新 Glue 端点的关联 SSH 密钥                 |

防止特权升级的一般建议是限制授予敏感权限的资源。上面的第一个示例很好地说明了敏感权限在资源范围较窄且不可能升级的情况下使用。

不合规代码示例

The following policy allows an attacker to update the code of any Lambda function. An attacker can achieve privilege escalation by altering the code of a Lambda that executes with high privileges.

```
import {aws_iam as iam} from 'aws-cdk-lib'

new iam.PolicyDocument({
    statements: [new iam.PolicyStatement({
        effect: iam.Effect.ALLOW,
        actions: ["lambda:UpdateFunctionCode"],
        resources: ["*"], // Noncompliant
    })],
})
```

合规解决方案

Narrow the policy such that only updates to the code of certain Lambda functions are allowed.

```
import {aws_iam as iam} from 'aws-cdk-lib'

new iam.PolicyDocument({
    statements: [new iam.PolicyStatement({
        effect: iam.Effect.ALLOW,
        actions: ["lambda:UpdateFunctionCode"],
        resources: ["arn:aws:lambda:us-east-2:123456789012:function:my-function:1"], // Noncompliant
    })],
})
```

## 4.密码算法应该是健壮的

Cipher algorithms should be robust

[强密码算法](https://en.wikipedia.org/wiki/Strong_cryptography)是抗密码分析的加密系统，它们不易受到诸如暴力攻击等众所周知的攻击。

一般建议只使用经过密码社区严格测试和推广的密码算法。

更具体地说，对于分组密码，不建议使用块大小小于 128 位的算法。

不合规代码示例

[加密](https://nodejs.org/api/crypto.html)内置模块：

```
crypto.createCipheriv("DES", key, iv); // 不合规：DES/3DES 不安全
crypto.createCipheriv("DES-EDE", key, ""); // 不合规：DES/3DES 不安全
crypto.createCipheriv("DES-EDE3", key, ""); // 不合规：DES/3DES 不安全
crypto.createCipheriv("RC2", key, iv); // 不合规：RC2 容易受到相关密钥攻击
crypto.createCipheriv("RC4", key, "");// 不合规：RC4 容易受到多种攻击
crypto.createCipheriv("BF", key, iv);// 不合规：Blowfish 使用 64 位块大小，这使其容易受到生日攻击
```

合规解决方案

[加密](https://nodejs.org/api/crypto.html)内置模块：

```
crypto.createCipheriv（“AES-256-GCM”，密钥，iv）；
```

## 5.加密密钥应稳健

Cryptographic keys should be robust

大多数加密系统都需要足够大的密钥才能抵御暴力攻击。

将针对以下用例检查[NIST 建议：](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf)

**数字签名生成**和**验证：**

- 对于 DSA，p ≥ 2048 且 q ≥ 224（`p`是密钥长度和`q`模数长度）
- 对于 RSA，n ≥ 2048（`n`是密钥长度）

**密钥协议**：

- 对于 DH 和 MQV，p ≥ 2048 且 q ≥ 224
- 对于 ECDH 和 ECMQV，n ≥ 224（例如：`secp192r1`是一条不合规曲线（`n`<224）但`secp224k1`合规（`n`>=224））

**对称密钥**：

- 密钥长度≥128位

`DES`对于那些被视为弱密码（无论密钥大小如何）的密码（例如），此规则不会引起问题`Blowfish`。

 

[crypto](https://nodejs.org/api/crypto.html) built-in module:

```
var { privateKey, publicKey } = crypto.generateKeyPairSync('rsa', {
  modulusLength: 1024,  // Noncompliant
  publicKeyEncoding:  { type: 'spki', format: 'pem' },
  privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
}); // Noncompliant: 1024 bits is too short for a RSA key pair

crypto.generateKeyPair('ec', {
  namedCurve: 'secp112r2',
  publicKeyEncoding:  { type: 'spki', format: 'pem' },
  privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
}, callback); // Noncompliant: secp112r2 curve doesn't provide enough security
```

合规解决方案

[crypto](https://nodejs.org/api/crypto.html) built-in module:

```
crypto.generateKeyPair('rsa', {
  modulusLength: 2048,  // Compliant
  publicKeyEncoding:  { type: 'spki', format: 'pem' },
  privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
}, callback); // Compliant

crypto.generateKeyPair('ec', {
  namedCurve: 'secp224k1',
  publicKeyEncoding:  { type: 'spki', format: 'pem' },
  privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
}, callback); // compliant
```

## 6.加密算法应与安全模式和填充方案一起使用

Encryption algorithms should be used with secure mode and padding scheme

加密算法应在适当的情况下使用安全模式和填充方案，以保证数据的机密性和完整性。

- 对于分组密码加密算法（例如 AES）：
  - ECB（电子密码本）密码模式不提供严格的消息保密性：在给定密钥下，任何给定的明文块始终会被加密为相同的密文块。切勿使用此模式。
  - CBC（密码块链接）模式本身仅提供数据机密性。此密码模式与填充一起使用时也容易受到[填充预言攻击](https://en.wikipedia.org/wiki/Padding_oracle_attack)。将 CBC 与消息认证代码一起使用可以提供数据完整性，并应能防止此类攻击。在实践中，该实现存在许多缺陷，建议完全避免使用带填充的 CBC。
  - 建议使用 GCM（Galois 计数器模式）模式，该模式[在内部](https://en.wikipedia.org/wiki/Galois/Counter_Mode#Mathematical_basis)使用零/无填充方案，因为它旨在提供数据真实性（完整性）和机密性。其他类似模式包括 CCM、CWC、EAX、IAPM 和 OCB。
- 对于RSA加密算法，推荐的填充方案是OAEP。

不合规代码示例

[加密](https://nodejs.org/api/crypto.html)内置模块：

```
crypto.createCipheriv("AES-128-CBC", key, iv); // 不合规：带有 PKCS5/7 的 CBC（默认设置）容易受到 oracle 填充攻击
crypto.createCipheriv("AES-128-ECB", key, ""); // 不合规：ECB 不提供严格的消息机密性
```

合规解决方案

[加密](https://nodejs.org/api/crypto.html)内置模块：

```
crypto.createCipheriv（“AES-256-GCM”，密钥，iv）；
```

## 7.应限制文件上传

File uploads should be restricted

处理文件上传时应应用以下最低限制：

- 文件上传文件夹，将不受信任的文件限制到特定文件夹。
- 上传文件的文件扩展名，以防止远程代码执行。

[此外，还应限制上传文件的大小，以防止拒绝服务攻击。规则S5693](https://csa-vcom-hsiip.yjt361.com/coding_rules#rule_key=javascript%3AS5693)涵盖了此要求 。

不合规代码示例

[formidable](https://www.npmjs.com/package/formidable) module:

```
const Formidable = require('formidable');

const form = new Formidable(); // Noncompliant, this form is not safe
form.uploadDir = ""; // because upload dir is not defined (by default os temp dir: /var/tmp or /tmp)
form.keepExtensions = true; // and file extensions are kept
```

[multer](https://www.npmjs.com/package/multer) (Express.js middleware) module:

```
const multer = require('multer');

let diskStorage = multer.diskStorage({ // Noncompliant: no destination specified
  filename: (req, file, cb) => {
    const buf = crypto.randomBytes(20);
    cb(null, buf.toString('hex'))
  }
});

// This upload is not safe as no destination specified, /var/tmp or /tmp will be used
let diskupload = multer({
  storage: diskStorage,
});
```

合规解决方案

[formidable](https://www.npmjs.com/package/formidable) module:

```
const Formidable = require('formidable');

const form = new Formidable(); // Compliant
form.uploadDir = "./uploads/";
form.keepExtensions = false;
```

[multer](https://www.npmjs.com/package/multer) (Express.js middleware) module:

```
const multer = require('multer');

let diskStorage = multer.diskStorage({  // Compliant
  filename: (req, file, cb) => {
    const buf = crypto.randomBytes(20);
    cb(null, buf.toString('hex'))
  },
  destination: (req, file, cb) => {
    cb(null, './uploads/')
  }
});

let diskupload = multer({
  storage: diskStorage,
});
```

## 8.JWT 应该用强密码算法进行签名和验证

JWT should be signed and verified with strong cipher algorithms

如果 JSON Web Token (JWT) 未使用强密码算法进行签名（或根本没有签名），攻击者可以伪造它并冒充用户身份。

- 不要使用`none`算法来签名或者验证令牌的有效性。
- 请勿使用未验证其签名的令牌。

不合规代码示例

[jsonwebtoken](https://www.npmjs.com/package/jsonwebtoken) library:

```
const jwt = require('jsonwebtoken');

let token = jwt.sign({ foo: 'bar' }, key, { algorithm: 'none' }); // Noncompliant: 'none' cipher doesn't sign the JWT (no signature will be included)

jwt.verify(token, key, { expiresIn: 360000 * 5, algorithms: ['RS256', 'none'] }, callbackcheck); // Noncompliant: 'none' cipher should not be used when verifying JWT signature
```

合规解决方案

[jsonwebtoken](https://www.npmjs.com/package/jsonwebtoken) library:

```
const jwt = require('jsonwebtoken');

let token = jwt.sign({ foo: 'bar' }, key, { algorithm: 'HS256' }); // Compliant

jwt.verify(token, key, { expiresIn: 360000 * 5, algorithms: ['HS256'] }, callbackcheck); // Compliant
```

## 9.跨源通信期间应验证来源

Origins should be verified during cross-origin communications

浏览器允许不同来源的 Window 对象之间[交换消息。](https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage)

因为任何窗口都可以从另一个窗口发送或接收消息，所以验证发送者/接收者的身份非常重要：

- 使用 postMessage 方法发送消息时，应该定义身份的接收者（`*`不应使用通配符关键字（ ））。
- 当收到带有消息事件的消息时，应使用来源和可能的源属性来验证发送者的身份。

不合规代码示例

When sending a message:

```
var iframe = document.getElementById("testiframe");
iframe.contentWindow.postMessage("secret", "*"); // Noncompliant: * is used
```

When receiving a message:

```
window.addEventListener("message", function(event) { // Noncompliant: no checks are done on the origin property.
      console.log(event.data);
 });
```

合规解决方案

When sending a message:

```
var iframe = document.getElementById("testsecureiframe");
iframe.contentWindow.postMessage("hello", "https://secure.example.com"); // Compliant
```

When receiving a message:

```
window.addEventListener("message", function(event) {

  if (event.origin !== "http://example.org") // Compliant
    return;

  console.log(event.data)
});
```

## 10.SSL/TLS 连接期间应验证服务器证书

Server certificates should be verified during SSL/TLS connections

验证 X.509 证书对于创建不易受到中间人攻击的安全 SSL/TLS 会话至关重要。

证书链验证包括以下步骤：

- 该证书由其父证书颁发机构或系统信任的根CA颁发。
- 每个 CA 都被允许颁发证书。
- 链中的每个证书都未过期。

不建议通过实现自定义证书链验证来重新发明轮子。

TLS 库提供了应该使用的内置证书验证功能。

不合规代码示例

There is no way to disable certificate verification in tls, https and request modules but it is possible to not reject request when verification fails.

[https](https://nodejs.org/api/https.html) built-in module:

```
let options = {
  hostname: 'www.example.com',
  port: 443,
  path: '/',
  method: 'GET',
  secureProtocol: 'TLSv1_2_method',
  rejectUnauthorized: false ; // Noncompliant
};

let req = https.request(options, (res) => {
  res.on('data', (d) => {
    process.stdout.write(d);
  });
}); // Noncompliant
```

[tls](https://nodejs.org/api/tls.html) built-in module:

```
let options = {
    secureProtocol: 'TLSv1_2_method',
    rejectUnauthorized: false ; // Noncompliant
};

let socket = tls.connect(443, "www.example.com", options, () => {
  process.stdin.pipe(socket);
  process.stdin.resume();
});  // Noncompliant
```

[request](https://www.npmjs.com/package/request) module:

```
let socket = request.get({
    url: 'www.example.com',
    secureProtocol: 'TLSv1_2_method',
    rejectUnauthorized: false ; // Noncompliant
});
```

合规解决方案

[https](https://nodejs.org/api/https.html) built-in module:

```
let options = {
  hostname: 'www.example.com',
  port: 443,
  path: '/',
  method: 'GET',
  secureProtocol: 'TLSv1_2_method'
};

let req = https.request(options, (res) => {
  res.on('data', (d) => {
    process.stdout.write(d);
  });
}); // Compliant: by default rejectUnauthorized  is set to true
```

[tls](https://nodejs.org/api/tls.html) built-in module:

```
let options = {
    secureProtocol: 'TLSv1_2_method'
};

let socket = tls.connect(443, "www.example.com", options, () => {
  process.stdin.pipe(socket);
  process.stdin.resume();
}); // Compliant: by default rejectUnauthorized  is set to true
```

[request](https://www.npmjs.com/package/request) module:

```
let socket = request.get({
    url: 'https://www.example.com/',
    secureProtocol: 'TLSv1_2_method' // Compliant
}); // Compliant: by default rejectUnauthorized  is set to true
```

## 11.在 SSL/TLS 连接期间应验证服务器主机名

为了建立不易受到中间人攻击的 SSL/TLS 连接，必须确保服务器提供正确的证书。

证书的主机名特定数据应与服务器主机名匹配。

不建议通过实现自定义主机名验证来重新发明轮子。

TLS/SSL 库提供了应使用的内置主机名验证功能。

不合规代码示例

[https](https://nodejs.org/api/https.html) built-in module:

```
let options = {
  hostname: 'www.example.com',
  port: 443,
  path: '/',
  method: 'GET',
  secureProtocol: 'TLSv1_2_method',
  checkServerIdentity: function() {} // Noncompliant: hostname is not verified
};

let req = https.request(options, (res) => {
  res.on('data', (d) => {
    process.stdout.write(d);
  });
}); // Noncompliant
```

[tls](https://nodejs.org/api/tls.html) built-in module:

```
let options = {
    secureProtocol: 'TLSv1_2_method',
    checkServerIdentity: function() {}  // Noncompliant: hostname is not verified
};

let socket = tls.connect(443, "www.example.com", options, () => {
  process.stdin.pipe(socket);
  process.stdin.resume();
});  // Noncompliant
```

[request](https://www.npmjs.com/package/request) module:

```
let socket = request.get({
    url: 'https://www.example.com',
    secureProtocol: 'TLSv1_2_method',
    checkServerIdentity: function() {}  // Noncompliant: hostname is not verified
});
```

合规解决方案

[https](https://nodejs.org/api/https.html) built-in module:

```
let options = {
  hostname: 'www.example.com',
  port: 443,
  path: '/',
  method: 'GET',
  secureProtocol: 'TLSv1_2_method'
};

let req = https.request(options, (res) => {
  res.on('data', (d) => {
    process.stdout.write(d);
  });
}); // Compliant: default checkServerIdentity function is secure
```

[tls](https://nodejs.org/api/tls.html) built-in module:

```
let options = {
    secureProtocol: 'TLSv1_2_method',
    checkServerIdentity: (servername, peer) => {
        if (servername !== "www.example.com") {
            return new Error ('Error');  // Compliant: there is at least one check
        }
    }
};

let socket = tls.connect(443, "www.example.com", options, () => {
  process.stdin.pipe(socket);
  process.stdin.resume();
}); // Compliant
```

[request](https://www.npmjs.com/package/request) module:

```
let socket = request.get({
    url: 'https://www.example.com/',
    secureProtocol: 'TLSv1_2_method' // Compliant
}); // Compliant:  default checkServerIdentity function is secure
```

## 12.不应使用弱 SSL/TLS 协议

当使用或允许不安全的 TLS 协议版本（即不同于“TLSv1.2”、“TLSv1.3”、“DTLSv1.2”或“DTLSv1.3”的协议）时，此规则会引发问题。

建议强制使用 TLS 1.2 作为最低协议版本，并禁用 TLS 1.0 等旧版本。如果不这样做，可能会为降级攻击打开大门：能够拦截连接的恶意行为者可以修改请求的协议版本并将其降级为安全性较低的版本。

在大多数情况下，使用默认系统配置不符合要求。事实上，应用程序可能会部署在具有不同配置的各种系统上。虽然在现代最新系统上使用系统默认值可能是安全的，但在较旧的系统上可能并非如此。因此，建议在每种情况下都明确设置安全配置。

不合规代码示例

`secureProtocol`, `minVersion`/`maxVersion` and `secureOptions` should not be set to use weak TLS protocols (TLSv1.1 and lower):

```
let options = {
  secureProtocol: 'TLSv1_method' // Noncompliant: TLS1.0 is insecure
};

let options = {
  minVersion: 'TLSv1.1',  // Noncompliant: TLS1.1 is insecure
  maxVersion: 'TLSv1.2'
};

let options = {
  secureOptions: constants.SSL_OP_NO_SSLv2 | constants.SSL_OP_NO_SSLv3 | constants.SSL_OP_NO_TLSv1
}; // Noncompliant TLS 1.1 (constants.SSL_OP_NO_TLSv1_1) is not disabled
```

[https](https://nodejs.org/api/https.html) built-in module:

```
let req = https.request(options, (res) => {
  res.on('data', (d) => {
    process.stdout.write(d);
  });
});  // Noncompliant
```

[tls](https://nodejs.org/api/tls.html) built-in module:

```
let socket = tls.connect(443, "www.example.com", options, () => { });  // Noncompliant
```

[request](https://www.npmjs.com/package/request) module:

```
let socket = request.get(options);
```

For [aws-cdk-lib.aws_apigateway.DomainName](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigateway.DomainName.html):

```
import { aws_apigateway as agw } from 'aws-cdk-lib';

new agw.DomainName(this, 'Example', {
    certificate: certificate,
    domainName: domainName,
    securityPolicy: agw.SecurityPolicy.TLS_1_0, // Noncompliant
});
```

For [aws-cdk-lib.aws_opensearchservice.Domain](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_opensearchservice.Domain.html):

```
import { aws_opensearchservice as os } from 'aws-cdk-lib';

new os.CfnDomain(this, 'Example', {
  domainEndpointOptions: {
    enforceHttps: true,
  },
}); // NonCompliant by default
```

合规解决方案

Set either `secureProtocol` or `secureOptions` or `minVersion` to use secure protocols only (TLSv1.2 and higher):

```
let options = {
  secureProtocol: 'TLSv1_2_method'
};
// or
let options = {
  secureOptions: constants.SSL_OP_NO_SSLv2 | constants.SSL_OP_NO_SSLv3 | constants.SSL_OP_NO_TLSv1 | constants.SSL_OP_NO_TLSv1_1
};
// or
let options = {
    minVersion: 'TLSv1.2'
};
```

[https](https://nodejs.org/api/https.html) built-in module:

```
let req = https.request(options, (res) => {
  res.on('data', (d) => {
    process.stdout.write(d);
  });
});
```

[tls](https://nodejs.org/api/tls.html) built-in module:

```
let socket = tls.connect(443, "www.example.com", options, () => { });
```

[request](https://www.npmjs.com/package/request) module:

```
let socket = request.get(options);
```

For [aws-cdk-lib.aws_apigateway.DomainName](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigateway.DomainName.html):

```
import { aws_apigateway as agw } from 'aws-cdk-lib';

new agw.DomainName(this, 'Example', {
    certificate: certificate,
    domainName: domainName,
    securityPolicy: agw.SecurityPolicy.TLS_1_2,
});
```

For [aws-cdk-lib.aws_opensearchservice.Domain](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_opensearchservice.Domain.html):

```
import { aws_opensearchservice as os } from 'aws-cdk-lib';

new os.CfnDomain(this, 'Example', {
  domainEndpointOptions: {
    enforceHttps: true,
    tlsSecurityPolicy: 'Policy-Min-TLS-1-2-2019-07',
  },
});
```

## 13.XML 解析器不应该容易受到 XXE 攻击

XML 标准允许使用在文档的 DOCTYPE 中声明的实体，这些实体可以是[内部的](https://www.w3.org/TR/xml/#sec-internal-ent)，也可以是[外部的](https://www.w3.org/TR/xml/#sec-external-ent)。

在解析XML文件时，会从文件系统或网络等外部存储中检索外部实体的内容，如果不采取任何限制措施，这可能会导致任意文件泄露或[服务器端请求伪造（SSRF）](https://owasp.org/www-community/attacks/Server_Side_Request_Forgery)漏洞。

建议使用以下解决方案之一来限制外部实体的解析：

- 如果 DOCTYPE 没有必要，则完全禁用所有 DOCTYPE 声明。
- 如果不需要外部实体，则完全禁用其声明。
- 如果需要外部实体，则：
  - 如果可用，使用 XML 处理器功能仅授权所需的协议（例如：https）。
  - 并使用实体解析器（以及可选的 XML 目录）来仅解析受信任的实体。

不合规代码示例

[libxmljs](https://github.com/libxmljs/libxmljs) module:

```
const libxmljs = require("libxmljs");
var fs = require('fs');

var xml = fs.readFileSync('xxe.xml', 'utf8');

var xmlDoc = libxmljs.parseXmlString(xml, { noblanks: true, noent: true, nocdata: true }); // Noncompliant: noent set to true
```

合规解决方案

[libxmljs](https://github.com/libxmljs/libxmljs) module:

```
const libxmljs = require("libxmljs");
var fs = require('fs');

var xml = fs.readFileSync('xxe.xml', 'utf8');

var xmlDoc = libxmljs.parseXmlString(xml); // Compliant: noent set to false by default
```