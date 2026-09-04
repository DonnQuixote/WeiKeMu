# 一、bug

## 1.不应使用“.equals()”来测试“Atomic”类的值

 ".equals()" should not be used to test the values of "Atomic" classes

`AtomicInteger`和`AtomicLong`extend `Number`，但它们与`Integer`和 不同`Long`，应以不同的方式处理。`AtomicInteger`和`AtomicLong`旨在支持对单个变量进行无锁、线程安全编程。 因此， an`AtomicInteger`永远只会“等于”其自身。 相反，您应该获取 `.get()`该值并对其进行比较。

不合规代码示例

```
AtomicInteger aInt1 = new AtomicInteger(0);
AtomicInteger aInt2 = new AtomicInteger(0);

if (aInt1.equals(aInt2)) { ... }  // Noncompliant
```

合规代码解决方案

```
AtomicInteger aInt1 = new AtomicInteger(0);
AtomicInteger aInt2 = new AtomicInteger(0);

if (aInt1.get() == aInt2.get()) { ... }
```

## 2.不应使用“=+”代替“+=”

"=+" should not be used instead of "+="

使用运算符对（`=+`，`=-`或`=!`）来代替单个运算符（`+=`， `-=`或`!=`），可以编译并运行，但不会产生预期的结果。

`=+`当使用、`=-`或时`=!`，两个运算符之间没有任何空格，并且后面至少有一个空格字符，则此规则会出现问题。

不合规代码示例

```
int target = -5;
int num = 3;

target =- num;  // Noncompliant; target = -3. Is that really what's meant?
target =+ num; // Noncompliant; target = 3
```

合规解决方案

```
int target = -5;
int num = 3;

target = -num;  // Compliant; intent to assign inverse value of num is clear
target += num;
```

## 3.使用“@SessionAttributes”的“@Controller”类必须在其“SessionStatus”对象上调用“setComplete”

"@Controller" classes that use "@SessionAttributes" must call "setComplete" on their "SessionStatus" objects

```
@Controller`使用的Spring`@SessionAttributes`旨在处理有状态/多帖子表单。此类 `@Controller`使用指定的`@SessionAttributes`在请求之间将数据存储在服务器上。会话结束时应清除该数据，但除非从 方法中`setComplete()`调用对象，否则 Spring 和 JVM 都不知道该这样做了。请注意，必须将对象作为参数传递给该方法。`SessionStatus``@RequestMapping``SessionStatus
```

不合规代码示例

```
@Controller
@SessionAttributes("hello")  // Noncompliant; this doesn't get cleaned up
public class HelloWorld {

  @RequestMapping("/greet", method = GET)
  public String greet(String greetee) {

    return "Hello " + greetee;
  }
}
```

合规解决方案

```
@Controller
@SessionAttributes("hello")
public class HelloWorld {

  @RequestMapping("/greet", method = GET)
  public String greet(String greetee) {

    return "Hello " + greetee;
  }

  @RequestMapping("/goodbye", method = POST)
  public String goodbye(SessionStatus status) {
    //...
    status.setComplete();
  }

}
```

## 4.“@NonNull”值不应设置为空

"@NonNull" values should not be set to null

`@NotNull`标记为、`@NonNull`或 的字段、参数和返回值`@Nonnull`被假定为具有非空值，并且在使用前通常不进行空值检查。因此，将这些值之一设置为`null`或未能在构造函数中设置此类字段可能会导致`NullPointerException`运行时出现 。

不合规代码示例

```
public class MainClass {

  @Nonnull
  private String primary;
  private String secondary;

  public MainClass(String color) {
    if (color != null) {
      secondary = null;
    }
    primary = color;  // Noncompliant; "primary" is Nonnull but could be set to null here
  }

  public MainClass() { // Noncompliant; "primary" is Nonnull but is not initialized
  }

  @Nonnull
  public String indirectMix() {
    String mix = null;
    return mix;  // Noncompliant; return value is Nonnull, but null is returned.
  }
```

## 5.默认包中不应使用“@SpringBootApplication”和“@ComponentScan”

"@SpringBootApplication" and "@ComponentScan" should not be used in the default package

`@ComponentScan`用于确定应用程序上下文中可用的 Spring Bean。可以通过`basePackageClasses`或`basePackages`（或其别名`value`）参数配置要扫描的包。如果未配置任何参数，`@ComponentScan`则仅考虑用它注释的类的包。当在`@ComponentScan` 属于默认包的类上使用 时，将扫描整个类路径。

这会减慢应用程序的启动速度，并且很可能应用程序无法启动， `BeanDefinitionStoreException`因为您最终扫描了 Spring Framework 包本身。

此规则在以下情况下会出现问题：

- `@ComponentScan`，`@SpringBootApplication`并`@ServletComponentScan`用于属于默认包的类
- `@ComponentScan`使用默认包明确配置

不合规代码示例

```
import org.springframework.boot.SpringApplication;

@SpringBootApplication // Noncompliant; RootBootApp is declared in the default package
public class RootBootApp {
...
}
@ComponentScan("")
public class Application {
...
}
```

合规解决方案

```
package hello;

import org.springframework.boot.SpringApplication;

@SpringBootApplication // Compliant; RootBootApp belongs to the "hello" package
public class RootBootApp {
...
}
```

## 6.不应使用“BigDecimal(double)”

"BigDecimal(double)" should not be used

由于浮点不精确，您不太可能从`BigDecimal(double)`构造函数中获得期望的值。

来自[JavaDocs](http://docs.oracle.com/javase/7/docs/api/java/math/BigDecimal.html#BigDecimal(double))：

> 此构造函数的结果可能有些难以预测。有人可能会认为，在 Java 中写入 new BigDecimal(0.1) 会创建一个 BigDecimal，它恰好等于 0.1（无标度值 1，标度为 1），但实际上它等于 0.10000000000000000055511151231257827021181583404541015625。这是因为 0.1 不能精确地表示为双精度数（或者，就此而言，不能表示为任意有限长度的二进制分数）。因此，尽管表面上如此，传递给构造函数的值并不完全等于 0.1。

相反，您应该使用`BigDecimal.valueOf`，它使用底层的字符串来消除浮点舍入误差，或者使用接受`String`参数的构造函数。

不合规代码示例

```
double d = 1.1;

BigDecimal bd1 = new BigDecimal(d); // Noncompliant; see comment above
BigDecimal bd2 = new BigDecimal(1.1); // Noncompliant; same result
```

合规解决方案

```
double d = 1.1;

BigDecimal bd1 = BigDecimal.valueOf(d);
BigDecimal bd2 = new BigDecimal("1.1"); // using String constructor will result in precise value
```

## 7.不应检查“compareTo”结果中的特定值

"compareTo" results should not be checked for specific values

虽然大多数`compareTo`方法返回 -1、0 或 1，但有些方法不返回，并且将结果`compareTo`与 0 以外的特定值进行测试可能会导致假阴性。

不合规代码示例

```
if (myClass.compareTo(arg) == -1) { // 不符合要求
  // ...
}
```

合规解决方案

```
if (myClass.compareTo(arg) < 0) {
  // ...
}
```

## 8.“compareTo” 不应重载

"compareTo" should not be overloaded

实现`Comparable<T>.compareTo`方法时，参数的类型必须 `Comparable`与声明中使用的类型相匹配。如果使用其他类型，则会导致重载而不是覆盖，这不太可能是我们的意图。

`compareTo`当类实现的方法的参数`Comparable<T>`与声明中使用的参数不同时，此规则会引发问题`Comparable`。

不合规代码示例

```
public class Foo {
  static class Bar implements Comparable<Bar> {
    public int compareTo(Bar rhs) {
      return -1;
    }
  }

  static class FooBar extends Bar {
    public int compareTo(FooBar rhs) {  // Noncompliant: Parameter should be of type Bar
      return 0;
    }
  }
}
```

合规解决方案

```
public class Foo {
  static class Bar implements Comparable<Bar> {
    public int compareTo(Bar rhs) {
      return -1;
    }
  }

  static class FooBar extends Bar {
    public int compareTo(Bar rhs) {
      return 0;
    }
  }
}
```

## 9.“compareTo” 不应返回“Integer.MIN_VALUE”

"compareTo" should not return "Integer.MIN_VALUE"

重要的是返回值的符号，而不是大小*。*`compareTo`返回`Integer.MIN_VALUE` 并不表示更高程度的不平等，这样做可能会导致错误，因为返回的值有时会被反转，期望负值变为正值。但是，反转会产生 而不是。`compareTo``Integer.MIN_VALUE``Integer.MIN_VALUE``Integer.MAX_VALUE`

不合规代码示例

```
public int compareTo(MyClass) {
  if (condition) {
    return Integer.MIN_VALUE;  // Noncompliant
  }
```

合规解决方案

```
public int compareTo(MyClass) {
  if (condition) {
    return -1;
  }

```

## 10.“Double.longBitsToDouble” 不应用于“int”

"Double.longBitsToDouble" should not be used for "int"

`Double.longBitsToDouble`期望一个 64 位`long`参数。向其传递一个较小的值（例如，），`int`而将其数学转换为，则`double`不会按预期工作，因为位的布局将被错误地解释，就像孩子试图使用成人的手套一样。

不合规代码示例

```
int i = 42;
double d = Double.longBitsToDouble(i); // 不合规
```

## 11. “equals”方法覆盖应该接受“Object”参数

"equals" method overrides should accept "Object" parameters

“equals”作为方法名称应该专门用于覆盖，`Object.equals(Object)`以防止任何混淆。

重载方法以接受特定类而不是`Object`参数是一种很诱人的做法，这样可以省去类比较检查。但是，当这是唯一的重载时，这种方法将无法按预期工作。

不合规代码示例

```
class MyClass {
  private int foo = 1;

  public boolean equals(MyClass o) {  // Noncompliant; does not override Object.equals(Object)
    return o != null && o.foo == this.foo;
  }

  public static void main(String[] args) {
    MyClass o1 = new MyClass();
    Object o2 = new MyClass();
    System.out.println(o1.equals(o2));  // Prints "false" because o2 an Object not a MyClass
  }
}

class MyClass2 {
  public boolean equals(MyClass2 o) {  // Ignored; `boolean equals(Object)` also present
    //..
  }

  public boolean equals(Object o) {
    //...
  }
}
```

合规解决方案

```
class MyClass {
  private int foo = 1;

  @Override
  public boolean equals(Object o) {
    if (this == o) {
        return true;
    }
    if (o == null || getClass() != o.getClass()) {
      return false;
    }

    MyClass other = (MyClass)o;
    return this.foo == other.foo;
  }

  /* ... */
}

class MyClass2 {
  public boolean equals(MyClass2 o) {
    //..
  }

  public boolean equals(Object o) {
    //...
  }
}
```

## 12.“equals(Object obj)” 和 “hashCode()” 应该成对覆盖

"equals(Object obj)" and "hashCode()" should be overridden in pairs

根据 Java 语言规范，`equals(Object)`和之间存在契约`hashCode()`：

> 如果两个对象根据该方法相等`equals(Object)`，则`hashCode`在两个对象上分别调用该方法必须产生相同的整数结果。
>
> 不要求如果两个对象根据该`equals(java.lang.Object)`方法不相等，那么 `hashCode`在两个对象上分别调用该方法必须产生不同的整数结果。
>
> 然而，程序员应该意识到，为不平等的对象产生不同的整数结果可能会提高哈希表的性能。

为了遵守该契约，这些方法应该同时被继承或同时被覆盖。

不合规代码示例

```
class MyClass {    // Noncompliant - should also override "hashCode()"

  @Override
  public boolean equals(Object obj) {
    /* ... */
  }

}
```

合规解决方案

```
class MyClass {    // Compliant

  @Override
  public boolean equals(Object obj) {
    /* ... */
  }

  @Override
  public int hashCode() {
    /* ... */
  }

}
```

## 13.“equals(Object obj)”应该测试参数类型

"equals(Object obj)" should test argument type

由于该`equals`方法采用泛型`Object`作为参数，因此可以将任何类型的对象传递给它。该方法不应假设它只会用于测试其类类型的对象。它必须检查参数的类型。

不合规代码示例

```
public boolean equals(Object obj) { // 不合规
  MyClass mc = (MyClass)obj;
  // ...
}
```

合规解决方案

```
public boolean equals(Object obj) {
  if (obj == null)
    return false;

  if (this.getClass() != obj.getClass())
    return false;

  MyClass mc = (MyClass)obj;
  // ...
}
```

## 14. “可外部化”类应该有无参数的构造函数

"Externalizable" classes should have no-arguments constructors

类`Externalizable`是处理自身`Serialization`和反序列化的类。在反序列化过程中，该过程的第一步是使用类的无参数构造函数进行默认实例化。因此，`Externalizable`没有无参数构造函数的类无法反序列化。

不合规代码示例

```
public class Tomato implements Externalizable {  // Noncompliant; no no-arg constructor

  public Tomato (String color, int weight) { ... }
}
```

合规解决方案

```
public class Tomato implements Externalizable {

  public Tomato() { ... }
  public Tomato (String color, int weight) { ... }
}
```

## 15.“getClass”不应该用于同步

"getClass" should not be used for synchronization

`getClass`不应用于非`final`类中的同步，因为子类将在与父类或彼此不同的对象上进行同步，尽管有`synchronized` 关键字，但仍允许多个线程同时进入代码块。

相反，对需要同步的类的名称进行硬编码，或者创建类`final`。

不合规代码示例

```
public class MyClass {
  public void doSomethingSynchronized(){
    synchronized (this.getClass()) {  // Noncompliant
      // ...
    }
  }
```

合规解决方案

```
public class MyClass {
  public void doSomethingSynchronized(){
    synchronized (MyClass.class) {
      // ...
    }
  }
```

## 16.不应在数组实例上调用“hashCode”和“toString”

"hashCode" and "toString" should not be called on array instances

虽然`hashCode`和`toString`可用于数组，但它们基本上没用。`hashCode`返回数组的“身份哈希码”，并`toString`返回几乎相同的值。这两种方法的输出实际上都没有反映数组的内容。相反，您应该将数组传递给相关的静态`Arrays`方法。

不合规代码示例

```
public static void main( String[] args )
{
    String argStr = args.toString(); // Noncompliant
    int argHash = args.hashCode(); // Noncompliant
```

合规解决方案

```
public static void main( String[] args )
{
    String argStr = Arrays.toString(args);
    int argHash = Arrays.hashCode(args);
```

## 17. 不应忽略“InterruptedException”

"InterruptedException" should not be ignored

`Interrupted例外`永远不应在代码中忽略，在这种情况下，简单地记录异常算作“忽略”。抛出异常会`InterruptedException`清除线程的中断状态，因此如果异常处理不当，线程被中断的信息将会丢失。相反，`Interrupted例外`应该立即重新抛出异常，或者在清除方法的状态后重新抛出异常，或者通过调用重新中断线程，`Thread.interrupt()`即使这应该是单线程应用程序。任何其他操作都有可能延迟线程关闭并丢失线程被中断的信息，甚至可能无法完成其任务。

类似地，`ThreadDeath`异常也应该被传播。根据其 JavaDoc：

> 如果`ThreadDeath`被方法捕获，则必须将其重新抛出，以便线程真正死亡。

不合规代码示例

```
public void run () {
  try {
    while (true) {
      // do stuff
    }
  }catch (InterruptedException e) { // Noncompliant; logging is not enough
    LOGGER.log(Level.WARN, "Interrupted!", e);
  }
}
```

合规解决方案

```
public void run () {
  try {
    while (true) {
      // do stuff
    }
  }catch (InterruptedException e) {
    LOGGER.log(Level.WARN, "Interrupted!", e);
    // Restore interrupted state...
    Thread.currentThread().interrupt();
  }
}
```

## 18.“iterator”不应返回“this”

"iterator" should not return "this"

Java 标准库中有两个类用于处理迭代：`Iterable<T>`和`Iterator<T>`。 `Iterable<T>`表示可以作为“for-each 循环”语句目标的数据结构， `Iterator<T>`表示正在进行的遍历的状态。`Iterable<T>`通常， 应该支持多次遍历。

通过返回自身`Iterator<T>`来实现，因为它的状态将被延续，所以它不支持多次遍历。`Iterable<t>``iterator()`

当实现和 `iterator()`的类的方法返回时，此规则会引发问题。`Iterable<T>``Iterator<t>``this`

不合规代码示例

```
class FooIterator implements Iterator<Foo>, Iterable<Foo> {
  private Foo[] seq;
  private int idx = 0;

  public boolean hasNext() {
    return idx < seq.length;
  }

  public Foo next() {
    return seq[idx++];
  }

  public Iterator<Foo> iterator() {
    return this; // Noncompliant
  }
  // ...
}
```

合规解决方案

```
class FooSequence implements Iterable<Foo> {
  private Foo[] seq;

  public Iterator<Foo> iterator() {
    return new Iterator<Foo>() {
      private int idx = 0;

      public boolean hasNext() {
        return idx < seq.length;
      }

      public Foo next() {
        return seq[idx++];
      }
    };
  }
  // ...
}
```

## 19.“Iterator.hasNext()”不应调用“Iterator.next()”

"Iterator.hasNext()" should not call "Iterator.next()"

调用`Iterator.hasNext()`不应有任何副作用，因此不应更改迭代器的状态。 `Iterator.next()`将迭代器前进一个项目。因此在 内部调用它`Iterator.hasNext()`会破坏 `hasNext()`合同，并会导致生产中出现意外行为。

不合规代码示例

```
public class FibonacciIterator implements Iterator<Integer>{
...
@Override
public boolean hasNext() {
  if(next() != null) {
    return true;
  }
  return false;
}
...
}
```

## 20.“Iterator.next()”方法应该抛出“NoSuchElementException”

"Iterator.next()" methods should throw "NoSuchElementException"

根据约定，当迭代没有更多元素时， 该`java.util.Iterator.next()`方法的任何实现都应抛出异常。迭代完成时的任何其他行为都可能导致此方法的用户出现意外行为。`NoSuchElementException``Iterator`

不合规代码示例

```
public class MyIterator implements Iterator<String>{
  ...
  public String next(){
    if(!hasNext()){
      return null;
    }
    ...
  }
}
```

合规解决方案

```
public class MyIterator implements Iterator<String>{
  ...
  public String next(){
    if(!hasNext()){
      throw new NoSuchElementException();
    }
    ...
  }
}
```

## 21.应该使用“notifyAll”

"notifyAll" should be used

`notify`和`notifyAll`都唤醒睡眠线程，但`notify`只唤醒一个，而`notifyAll` 唤醒所有线程。由于`notify`可能无法唤醒正确的线程，因此`notifyAll`应改为使用。

不合规代码示例

```
class MyThread extends Thread{

  @Override
  public void run(){
    synchronized(this){
      // ...
      notify();  // Noncompliant
    }
  }
}
```

合规解决方案

```
class MyThread extends Thread{

  @Override
  public void run(){
    synchronized(this){
      // ...
      notifyAll();
    }
  }
}
```

## 22.“null” 不应与“Optional”一起使用

"null" should not be used with "Optional"

的概念`Optional`是，它将在可能导致错误时使用`null`。在某种程度上，它取代了`null`，并且当`Optional`使用时，永远不会有返回或接收`null`调用的问题。

不合规代码示例

```
public void doSomething () {
  Optional<String> optional = getOptional();
  if (optional != null) {  // Noncompliant
    // do something with optional...
  }
  Optional<String> text = null; // Noncompliant, a variable whose type is Optional should never itself be null
  // ...
}

@Nullable // Noncompliant
public Optional<String> getOptional() {
  // ...
  return null;  // Noncompliant
}
```

合规解决方案

```
public void doSomething () {
  Optional<String> optional = getOptional();
  optional.ifPresent(
    // do something with optional...
  );
  Optional<String> text = Optional.empty();
  // ...
}

public Optional<String> getOptional() {
  // ...
  return Optional.empty();
}
```

## 23.应使用有效索引调用“PreparedStatement”和“ResultSet”方法

"PreparedStatement" and "ResultSet" methods should be called with valid indices

a 中的参数`PreparedStatement`的索引从 1 开始，而不是从 0 开始，因此使用任何`PreparedStatement` 小于 1 的 a 的“set”方法都是错误的，使用高于参数数量的索引也是如此。同样的索引样式也适用于 `ResultSet`。

不合规代码示例

```
PreparedStatement ps = con.prepareStatement("SELECT fname, lname FROM employees where hireDate > ? and salary < ?");
ps.setDate(0, date);  // Noncompliant
ps.setDouble(3, salary);  // Noncompliant

ResultSet rs = ps.executeQuery();
while (rs.next()) {
  String fname = rs.getString(0);  // Noncompliant
  // ...
}
```

合规解决方案

```
PreparedStatement ps = con.prepareStatement("SELECT fname, lname FROM employees where hireDate > ? and salary < ?");
ps.setDate(1, date);
ps.setDouble(2, salary);

ResultSet rs = ps.executeQuery();
while (rs.next()) {
  String fname = rs.getString(1);
  // ...
}
```

## 24.“随机”对象应该被重复使用

"Random" objects should be reused

每次需要随机值时都创建一个新`Random`对象效率很低，并且可能会产生不随机的数字（具体取决于 JDK）。为了提高效率和随机性，请创建一个单独的`Random`，然后存储并重复使用它。

构造函数`Random()`每次都会尝试为种子设置一个不同的值。但是，无法保证种子是随机的，甚至是均匀分布的。某些 JDK 会使用当前时间作为种子，这使得生成的数字根本不随机。

`Random`此规则查找每次调用方法时都会创建新的情况。

不合规代码示例

```
public void doSomethingCommon() {
  Random rand = new Random();  // Noncompliant; new instance created with each invocation
  int rValue = rand.nextInt();
  //...
```

合规解决方案

```
private Random rand = SecureRandom.getInstanceStrong();  // SecureRandom is preferred to Random

public void doSomethingCommon() {
  int rValue = this.rand.nextInt();
  //...
```

## 25.应该使用“read”和“readLine”返回值

当调用某个方法并返回从某个数据源读取的数据时，应该存储该数据而不是将其丢弃。任何其他操作都肯定是错误的。

当以下任何一个的返回值被忽略或仅仅被空检查时，此规则会引发问题：`BufferedReader.readLine()`，， `Reader.read()`以及任何子类中的这些方法。

"read" and "readLine" return values should be used

不合规代码示例

```
public void doSomethingWithFile(String fileName) {
  BufferedReader buffReader = null;
  try {
    buffReader = new BufferedReader(new FileReader(fileName));
    while (buffReader.readLine() != null) { // Noncompliant
      // ...
    }
  } catch (IOException e) {
    // ...
  }
}
```

合规解决方案

```
public void doSomethingWithFile(String fileName) {
  BufferedReader buffReader = null;
  try {
    buffReader = new BufferedReader(new FileReader(fileName));
    String line = null;
    while ((line = buffReader.readLine()) != null) {
      // ...
    }
  } catch (IOException e) {
    // ...
  }
}
```

## 26.不应调用“runFinalizersOnExit”

"runFinalizersOnExit" should not be called

默认情况下，在 JVM 退出时运行终结器是禁用的。可以使用`System.runFinalizersOnExit`和 启用它`Runtime.runFinalizersOnExit`，但这两种方法都被弃用，因为它们本质上是不安全的。

根据 Oracle Javadoc：

> 这可能会导致在其他线程同时操作这些对象时在活动对象上调用终结器，从而导致不稳定的行为或死锁。

如果您确实想在虚拟机开始其关机序列时执行某些操作，则应该附加一个关机挂钩。

不合规代码示例

```
public static void main(String [] args) {
  ...
  System.runFinalizersOnExit(true);  // Noncompliant
  ...
}

protected void finalize(){
  doSomething();
}
```

合规解决方案

```
public static void main(String [] args) {
  Runtime.addShutdownHook(new Runnable() {
    public void run(){
      doSomething();
    }
  });
  //...公共静态void main（String [] args）{
  Runtime.addShutdownHook（new Runnable（）{
    公共无效运行（）{
      做某事（）；
    }
  });
  //...
```

## 27.“ScheduledThreadPoolExecutor” 不应有 0 个核心线程

"ScheduledThreadPoolExecutor" should not have 0 core threads

`java.util.concurrent.ScheduledThreadPoolExecutor`的池大小为`corePoolSize`，因此设置`corePoolSize` 为零意味着执行程序将没有线程并且不运行任何操作。

`corePoolSize`此规则检测通过其设置器或对象构造函数设置为零的实例。

不合规代码示例

```
public void do(){

  ScheduledThreadPoolExecutor stpe1 = new ScheduledThreadPoolExecutor(0); // Noncompliant

  ScheduledThreadPoolExecutor stpe2 = new ScheduledThreadPoolExecutor(POOL_SIZE);
  stpe2.setCorePoolSize(0);  // Noncompliant

  ...
```

## 28.不可序列化类的“可序列化”内部类应该是“静态的”

"Serializable" inner classes of non-serializable classes should be "static"

序列化非`static`内部类将导致尝试序列化外部类。如果外部类不可序列化，则序列化将失败，从而导致运行时错误。

创建内部类`static`（即“嵌套”）可避免此问题，因此`static`如果可能的话，应该使用内部类。但是，您应该知道内部类和嵌套类之间存在语义差异：

- 内部类只能在外部类实例的上下文中实例化。
- 嵌套（`static`）类可以独立于外部类进行实例化。

不合规代码示例

```
public class Pomegranate {
  // ...

  public class Seed implements Serializable {  // Noncompliant; serialization will fail
    // ...
  }
}
```

合规解决方案

```
public class Pomegranate {
  // ...

  public static class Seed implements Serializable {
    // ...
  }
}
```

## 29.“字符串”调用不应超出其范围

"String" calls should not go beyond their bounds

正如你不能把某个东西切成三半一样，你不能抓取`substring`在原始 边界之外开始或结束 的 `String`，你不能使用`substring`来获取 的反转部分`String`，也不能获取 在开始之前或结束之后`charAt`的 值。`String`

此规则检测何时将负文字或`String::length`作为参数传递给`String::substring`、 `String::charAt`以及相关方法。

## 不合规代码示例

```
String speech = "Now is the time for all good people to come to the aid of their country.";

String substr1 = speech.substring(-1, speech.length());  // Noncompliant; start and end values both bad
String substr2 = speech.substring(speech.length(), 0); // Noncompliant, start value must be < end value
char ch = speech.charAt(speech.length());  // Noncompliant
```

## 合规解决方案

```
String speech = "Now is the time for all good people to come to the aid of their country.";

String substr1 = speech; // Closest correct values to original code yield whole string
String substr2 = new StringBuilder(speech).reverse().toString()
char ch = speech.charAt(speech.length()-1);
```

## 30.“StringBuilder”和“StringBuffer”不应使用字符实例化

"StringBuilder" and "StringBuffer" should not be instantiated with a character

用字符来实例化`StringBuilder`或`StringBuffer`具有误导性，因为大多数 Java 开发人员会认为字符是 的初始值`StringBuffer`。

实际情况是，字符的 int 表示用于确定的初始大小`StringBuffer`。

不合规代码示例

```
StringBuffer foo = new StringBuffer('x');   //equivalent to StringBuffer foo = new StringBuffer(120);
```

合规解决方案

```
StringBuffer foo = new StringBuffer("x");
```

## 31.应该在“Object.finalize()”实现结束时调用“super.finalize()”

"super.finalize()" should be called at the end of "Object.finalize()" implementations

`Object.finalize()`必须谨慎地重写该方法以释放一些系统资源。

`super.finalize()`如果父实现也必须处置一些系统资源，则强烈建议在此方法实现末尾调用。

不合规代码示例

```
protected void finalize() {   // Noncompliant; no call to super.finalize();
  releaseSomeResources();
}

protected void finalize() {
  super.finalize();  // Noncompliant; this call should come last
  releaseSomeResources();
}
```

合规解决方案

```
protected void finalize() {
  releaseSomeResources();
  super.finalize();
}
```

## 32.不应直接调用“Thread.run()”

"Thread.run()" should not be called directly

该方法的目的`Thread.run()`是在单独的专用线程中执行代码。直接调用此方法没有意义，因为它会导致其代码在当前线程中执行。

要获得预期的行为，请调用该`Thread.start()`方法。

不合规代码示例

```
Thread myThread = new Thread(runnable);
myThread.run(); // Noncompliant
```

合规解决方案

```
Thread myThread = new Thread(runnable);
myThread.start(); // Compliant
```

## 33.当不再使用时，应该清理“ThreadLocal”变量

"ThreadLocal" variables should be cleaned up when no longer used

`ThreadLocal`一旦持有线程不再活动，变量就应该被垃圾回收。当持有线程被重新使用时，可能会发生内存泄漏，而使用线程池的应用服务器就是这种情况。

为了避免此类问题，建议始终`ThreadLocal`使用该`remove()`方法删除当前线程的变量值来清理变量`ThreadLocal`。

此外，调用`set(null)`remove 操作可能会保留对`this`map 中指针的引用，这在某些情况下可能会导致内存泄漏。使用`remove`更安全，可以避免此问题。

不合规代码示例

```
public class ThreadLocalUserSession implements UserSession {

  private static final ThreadLocal<UserSession> DELEGATE = new ThreadLocal<>();

  public UserSession get() {
    UserSession session = DELEGATE.get();
    if (session != null) {
      return session;
    }
    throw new UnauthorizedException("User is not authenticated");
  }

  public void set(UserSession session) {
    DELEGATE.set(session);
  }

   public void incorrectCleanup() {
     DELEGATE.set(null); // Noncompliant
   }

  // some other methods without a call to DELEGATE.remove()
}
```

合规解决方案

```
public class ThreadLocalUserSession implements UserSession {

  private static final ThreadLocal<UserSession> DELEGATE = new ThreadLocal<>();

  public UserSession get() {
    UserSession session = DELEGATE.get();
    if (session != null) {
      return session;
    }
    throw new UnauthorizedException("User is not authenticated");
  }

  public void set(UserSession session) {
    DELEGATE.set(session);
  }

  public void unload() {
    DELEGATE.remove(); // Compliant
  }

  // ...
}
```

## 34.“toArray” 应该传递正确类型的数组

"toArray" should be passed an array of the proper type

如果没有参数，该`Collections.toArray`方法将返回一个`Object []`，如果您尝试将其转换为正确类的数组，则在运行时会导致 `ClassCastException`。相反，请将正确类型的数组传递给调用。

不合规代码示例

```
public String [] getStringArray(List<String> strings) {
  return (String []) strings.toArray();  // Noncompliant; ClassCastException thrown
}
```

合规解决方案

```
public String [] getStringArray(List<String> strings) {
  return strings.toArray(new String[0]);
}
```

## 35.“toString()”和“clone()”方法不应该返回null

"toString()" and "clone()" methods should not return null

对对象调用`toString()`或`clone()`应始终返回字符串或对象。返回`null` 反而违反了方法的隐式契约。

不合规代码示例

```
public String toString () {
  if (this.collection.isEmpty()) {
    return null; // Noncompliant
  } else {
    // ...
```

合规解决方案

```
public String toString () {
  if (this.collection.isEmpty()) {
    return "";
  } else {
    // ...
```

## 36.“volatile”变量不应与复合运算符一起使用

"volatile" variables should not be used with compound operators

在原始字段上使用复合运算符以及增量和减量（以及在`boolean`s 的情况下的切换）不是原子操作。也就是说，它们不会在一个步骤中发生。例如，当`volatile`原始字段增加或减少时，如果线程在更新步骤中交错，则存在数据丢失的风险。相反，请使用保证原子性的类（例如） `AtomicInteger`，或同步访问。

不合规代码示例

```
private volatile int count = 0;
private volatile boolean boo = false;

public void incrementCount() {
  count++;  // Noncompliant
}

public void toggleBoo(){
  boo = !boo;  // Noncompliant
}
```

合规解决方案

```
private AtomicInteger count = 0;
private boolean boo = false;

public void incrementCount() {
  count.incrementAndGet();
}

public synchronized void toggleBoo() {
  boo = !boo;
}
```

## 37.当持有多个锁时，不应调用“wait”

"wait" should not be called when multiple locks are held

当两个锁同时被持有时，调用`wait`只会释放其中一个。另一个将被持有，直到其他线程请求锁定等待的对象。如果没有无关代码尝试锁定该对象，则所有其他线程都将被锁定，从而导致死锁。

不合规代码示例

```
synchronized (this.mon1) {  // threadB can't enter this block to request this.mon2 lock & release threadA
	synchronized (this.mon2) {
		this.mon2.wait();  // Noncompliant; threadA is stuck here holding lock on this.mon1
	}
}
```

## 38.仅当对象上明显存在锁时才应调用“wait”、“notify”和“notifyAll”

"wait", "notify" and "notifyAll" should only be called when a lock is obviously held on an object

根据约定，方法`Object.wait(...)`和应该由对象监视器的所有者线程调用。如果不是这种情况，`Object.notify()`则会引发异常。此规则通过强制仅在方法或语句内调用其中一个方法来强化此约束。`Object.notifyAll()``IllegalMonitorStateException``synchronized`

不合规代码示例

```
private void removeElement() {
  while (!suitableCondition()){
    obj.wait();
  }
  ... // Perform removal
}
```

or

```
private void removeElement() {
  while (!suitableCondition()){
    wait();
  }
  ... // Perform removal
}
```

合规解决方案

```
private void removeElement() {
  synchronized(obj) {
    while (!suitableCondition()){
      obj.wait();
    }
    ... // Perform removal
  }
}
```

or

```
private synchronized void removeElement() {
  while (!suitableCondition()){
    wait();
  }
  ... // Perform removal
}
```

## 39.当持有锁时，应该使用“wait（...）”而不是“Thread.sleep（...）”

"wait(...)" should be used instead of "Thread.sleep(...)" when a lock is held

如果`Thread.sleep(...)`在当前线程持有锁时调用，则可能会导致性能和可伸缩性问题，甚至更糟的是，由于持有锁的线程的执行被冻结，会导致死锁。最好调用`wait(...)`监视器对象暂时释放锁并允许其他线程运行。

不合规代码示例

```
public void doSomething(){
  synchronized(monitor) {
    while(notReady()){
      Thread.sleep(200);
    }
    process();
  }
  ...
}
```

合规解决方案

```
public void doSomething(){
  synchronized(monitor) {
    while(notReady()){
      monitor.wait(200);
    }
    process();
  }
  ...
}
```

## 40.“for”循环更新子句应该将计数器移向正确的方向

A "for" loop update clause should move the counter in the right direction

计数器朝错误方向移动的循环`for`不是无限循环。由于回绕，循环最终会达到其停止条件，但在此过程中，它会比预期运行更多次，可能会导致意外行为。

不合规代码示例

```
public void doSomething(String [] strings) {
  for (int i = 0; i < strings.length; i--) { // Noncompliant;
    String string = strings[i];  // ArrayIndexOutOfBoundsException when i reaches -1
    //...
  }
```

合规解决方案

```
public void doSomething(String [] strings) {
  for (int i = 0; i < strings.length; i++) {
    String string = strings[i];
    //...
  }
```

## 41.条件结构中的所有分支不应该具有完全相同的实现

All branches in a conditional structure should not have exactly the same implementation

`switch`让or链中的所有分支都`if`使用相同的实现是错误的。要么是复制粘贴错误，应该执行不同的操作，要么根本就不应该有`switch`/链

不合规代码示例

```
if (b == 0) {  // Noncompliant
  doOneMoreThing();
} else {
  doOneMoreThing();
}

int b = a > 12 ? 4 : 4;  // Noncompliant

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

例外

This rule does not apply to `if` chains without `else`-s, or to `switch`-es without `default` clauses.

```
if(b == 0) {    //no issue, this could have been done on purpose to make the code more readable
  doSomething();
} else if(b == 1) {
  doSomething();
}
```

## 42.正则表达式中的替代项与锚点一起使用时应进行分组

Alternatives in regular expressions should be grouped when used with anchors

在正则表达式中，锚点（`^`、`$`、和）的优先级高于运算符。因此，在正则表达式中，例如，将锚定在开头、 结尾，并且根本`\A`不锚定。通常预期的行为是所有替代方案都锚定在两端。为了实现这一点，应在替代方案周围使用非捕获组。`\Z``\z``|``^alt1|alt2|alt3$``alt1``alt3``alt2`

如果希望每个锚点仅适用于一个替代方案，则在锚点和它们适用的部分周围添加（非捕获）组将明确哪些部分是锚定的，并避免读者误解优先级或更改它，因为他们错误地认为优先级不是预期的。

不合规代码示例

```
^a|b|c$
```

合规解决方案

```
^(?:a|b|c)$
```

or

```
^a$|^b$|^c$
```

or, if you do want the anchors to only apply to `a` and `c` respectively:

```
(?:^a)|b|(?:c$)
```

## 43.Assertion 方法不应该在捕获错误的 try-catch 的 try 块中使用

Assertion methods should not be used within the try block of a try-catch catching an Error

Assertion 方法抛出“ `java.lang.AssertionError`”。如果此调用是在 try-catch 的 try 块内完成的，并引发了类似的错误，则应确保测试异常的某些属性。否则，断言永远不会失败。

不合规代码示例

```
@Test
public void should_throw_assertion_error() {
  try {
    throwAssertionError();
    Assert.fail("Expected an AssertionError!"); // Noncompliant, the AssertionError will be caught and the test will never fail.
  } catch (AssertionError e) {}
}

private void throwAssertionError() {
  throw new AssertionError("My assertion error");
}
```

合规解决方案

```
assertThrows(AssertionError.class, () -> throwAssertionError());
try {
   throwAssertionError();
   Assert.fail("Expected an AssertionError!"); // Compliant, we made sure to test that the correct error is raised
 } catch (AssertionError e) {
   Assert.assertThat(e.getMessage(), is("My assertion error"));
 }
```

## 44.不应进行不兼容类型的比较断言

Assertions comparing incompatible types should not be made

比较不兼容类型的断言总是会失败，而否定断言总是会通过。在最好的情况下，否定断言毫无用处。在最坏的情况下，开发人员在注意到错误断言之前浪费了时间尝试修复代码逻辑。

不同类型有：

- 将原始值与 null 进行比较
- 将对象与不相关的原始对象进行比较（例如，将字符串与 int 进行比较）
- 比较不相关的类别
- 将数组与非数组进行比较
- 比较两个不同类型的数组

此规则还引发了否定断言中不相关`class`和/`interface`或不相关`interface`类型的问题。因为除了某些极端情况外，这些类型更有可能不相似。并且在否定断言中，没有测试失败来告知开发人员这种不寻常的比较。

不合规代码示例

```
interface KitchenTool {}
interface Plant {}
class Spatula implements KitchenTool {}
class Tree implements Plant {}

void assertValues(int size,
                  Spatula spatula, KitchenTool tool,  KitchenTool[] tools,
                  Tree    tree,    Plant       plant, Tree[]        trees) {

  // Whatever the given values, those negative assertions will always pass due to dissimilar types:
  assertThat(size).isNotNull();           // Noncompliant; primitives can not be null
  assertThat(spatula).isNotEqualTo(tree); // Noncompliant; unrelated classes
  assertThat(tool).isNotSameAs(tools);    // Noncompliant; array & non-array
  assertThat(trees).isNotEqualTo(tools);  // Noncompliant; incompatible arrays

  // Those assertions will always fail
  assertThat(size).isNull();                       // Noncompliant
  assertThat(spatula).isEqualTo(tree);             // Noncompliant

  // Those negative assertions are more likely to always pass
  assertThat(spatula).isNotEqualTo(plant); // Noncompliant; unrelated class and interface
  assertThat(tool).isNotEqualTo(plant);    // Noncompliant; unrelated interfaces
}
```

## 45.Assertions 不应该在生产代码中使用

Assertions should not be used in production code

Assertions 旨在用于**测试**代码，而不是**生产**代码。这很令人困惑，并且可能会导致 `ClassNotFoundException`构建工具仅在测试范围内提供所需的依赖项。

`Error`此外，断言将抛出：的子类`AssertionError`，这在生产代码中应该避免。

当任何用于测试的断言在生产代码中使用时，此规则都会引发问题。

## 46.Assertions 不应该将对象与其自身进行比较

Assertions should not compare an object to itself

将一个对象与其自身进行比较的断言更有可能是由于开发人员的粗心而产生的错误。

当实际表达式与预期表达式匹配时，此规则会引发问题。

不合规代码示例

```
assertThat(actual).isEqualTo(actual); // Noncompliant
```

合规解决方案

```
assertThat(actual).isEqualTo(expected);
```

## 47.AssertJ 断言“allMatch”和“doesNotContains”也应该测试是否为空

AssertJ assertions "allMatch" and "doesNotContains" should also test for emptiness

AssertJ 断言`allMatch`和`doesNotContains`空列表始终返回 true，无论谓词的内容如何。尽管是正确的，但您应该明确说明您是否期望空列表，方法是除了调用断言之外还添加 `isEmpty()`/ `isNotEmpty()`，或者进一步测试列表的内容。这将证明无用的谓词是合理的，以提高清晰度或增加测试的可靠性。

当使用列出的任何方法而没有断言列表是否为空并且没有测试内容时，此规则会引发问题。

针对性方法：

- `allMatch`
- `allSatisfy`
- `doesNotContain`
- `doesNotContainSequence`
- `doesNotContainSubsequence`
- `doesNotContainAnyElementsOf`

不合规代码示例

```
List<String> logs = getLogs();

assertThat(logs).allMatch(e -> e.contains(“error”)); // Noncompliant, this test pass if logs are empty!
assertThat(logs).doesNotContain("error"); // Noncompliant, do you expect any log?
```

合规解决方案

```
List<String> logs = getLogs();

assertThat(logs).isNotEmpty().allMatch(e -> e.contains(“error”));
// Or
assertThat(logs).hasSize(5).allMatch(e -> e.contains(“error”));
// Or
assertThat(logs).isEmpty();

// Despite being redundant, this is also acceptable since it explains why you expect an empty list
assertThat(logs).doesNotContain("error").isEmpty();
// or test the content of the list further
assertThat(logs).contains("warning").doesNotContain("error");
```

## 48.带有“消费者”参数的 AssertJ 断言应该包含消费者内部的assertion 

AssertJ assertions with "Consumer" arguments should contain assertion inside consumers

AssertJ 断言以`Consumer`对象为参数，应包含“要求”，这些要求本身应表达为assertion 。这涉及以下方法：[allSatisfy](http://joel-costigliola.github.io/assertj/core-8/api/org/assertj/core/api/AbstractIterableAssert.html#allSatisfy-java.util.function.Consumer-)、 [anySatisfy](http://joel-costigliola.github.io/assertj/core-8/api/org/assertj/core/api/AbstractIterableAssert.html#anySatisfy-java.util.function.Consumer-)、 [hasOnlyOneElementSatisfying](http://joel-costigliola.github.io/assertj/core-8/api/org/assertj/core/api/AbstractIterableAssert.html#hasOnlyOneElementSatisfying-java.util.function.Consumer-)、 [isInstanceOfSatisfying](https://tinyurl.com/yxnzt6pj)、 [noneSatisfy](http://joel-costigliola.github.io/assertj/core-8/api/org/assertj/core/api/AbstractIterableAssert.html#noneSatisfy-java.util.function.Consumer-)、 [satisfies](http://joel-costigliola.github.io/assertj/core-8/api/org/assertj/core/api/AbstractAssert.html#satisfies-java.util.function.Consumer-)、 [satisfiesAnyOf](http://joel-costigliola.github.io/assertj/core-8/api/org/assertj/core/api/AbstractAssert.html#satisfiesAnyOf-java.util.function.Consumer-java.util.function.Consumer-)、 [zipSatisfy](http://joel-costigliola.github.io/assertj/core-8/api/org/assertj/core/api/AbstractIterableAssert.html#zipSatisfy-java.lang.Iterable-java.util.function.BiConsumer-)。

这些方法假设 会 `Consumer` 自行执行断言。如果您没有在 中执行任何断言 `Consumer`，则可能意味着您无意中只部分测试了您的对象。

`Consumer`当上述任何方法的参数不包含任何断言时，此规则就会引发问题。

不合规代码示例

```
assertThat(myObject).isInstanceOfSatisfying(String.class, s -> "Hello".equals(s)); // Noncompliant - not testing the string value
assertThat(myObject).satisfies("Hello"::equals); // Noncompliant - not testing the string value
```

合规解决方案

```
assertThat(myObject).isInstanceOfSatisfying(String.class, s -> assertThat(s).isEqualTo("Hello"));
assertThat(myObject).satisfies(obj -> assertThat(obj).isEqualTo("Hello"));
```

## 49.应应用 AssertJ 配置

AssertJ configuration should be applied

仅当您呼叫或 时， A`org.assertj.core.configuration.Configuration`才会生效。`Configuration.apply()``Configuration.applyAndDisplay()`

当设置配置但没有适当的调用来应用它们时，此规则会引发问题。

不合规代码示例

```
Configuration configuration = new Configuration(); // Noncompliant, this configuration will not be applied.
configuration.setComparingPrivateFields(true);{code}
```

合规解决方案

```
Configuration configuration = new Configuration();
configuration.setComparingPrivateFields(true);
configuration.applyAndDisplay();
// Alternatively: configuration.apply();
```

## 50.设置assertion 上下文的 AssertJ 方法应该位于assertion 之前

AssertJ methods setting the assertion context should come before an assertion

[在调用assertion 之前，必须在AssertJ](https://assertj.github.io/doc/)中描述、设置错误消息或添加比较器，否则设置将不予考虑。

当其中一种方法（以及所有类似的方法）出现时，此规则会引发一个问题：

- `as`
- `describedAs`
- `withFailMessage`
- `overridingErrorMessage`
- `usingComparator`
- `usingElementComparator`
- `extracting`
- `filteredOn`

被调用时无需随后调用 AssertJ assertion 。

不合规代码示例

```
assertThat(actual).isEqualTo(expected).as("Description"); // Noncompliant
assertThat(actual).isEqualTo(expected).withFailMessage("Fail message"); // Noncompliant
assertThat(actual).isEqualTo(expected).usingComparator(new CustomComparator()); // Noncompliant
```

合规解决方案

```
assertThat(actual).as("Description").isEqualTo(expected);
assertThat(actual).withFailMessage("Fail message").isEqualTo(expected);
assertThat(actual).usingComparator(new CustomComparator()).isEqualTo(expected);
```

## 51.lazy-initialized members的分配应该是双重检查锁定的最后一步

双重检查锁定可用于`volatile`字段的延迟初始化，但前提是字段赋值是 `synchronized`块中的最后一步。否则，您将面临线程访问半初始化对象的风险。

Assignment of lazy-initialized members should be the last step with double-checked locking

不合规代码示例

```
public class MyClass {

  private volatile List<String> strings;

  public List<String> getStrings() {
    if (strings == null) {  // check#1
      synchronized(MyClass.class) {
        if (strings == null) {
          strings = new ArrayList<>();  // Noncompliant
          strings.add("Hello");  //When threadA gets here, threadB can skip the synchronized block because check#1 is false
          strings.add("World");
        }
      }
    }
    return strings;
  }
}
```

合规解决方案

```
public class MyClass {

  private volatile List<String> strings;

  public List<String> getStrings() {
    if (strings == null) {  // check#1
      synchronized(MyClass.class) {
        if (strings == null) {
          List<String> tmpList = new ArrayList<>();
          tmpList.add("Hello");
          tmpList.add("World");
          strings = tmpList;
        }
      }
    }
    return strings;
  }
}
```

## 52.正则表达式中的反向引用应该仅引用在引用之前匹配的捕获组

Back references in regular expressions should only refer to capturing groups that are matched before the reference

当正则表达式中的反向引用引用尚未定义（或根本没有定义）的捕获组时，它永远无法匹配。`PatternSyntaxException`在这种情况下，命名反向引用会抛出一个；数字反向引用在无法匹配时会默默失败，只是使匹配失败。

当组是在反向引用之前但在不同的控制路径上定义时（例如`(.)|\1`），这也会导致反向引用永远无法匹配的情况。

不合规代码示例

```
Pattern.compile("\\1(.)"); // Noncompliant, group 1 is defined after the back reference
Pattern.compile("(.)\\2"); // Noncompliant, group 2 isn't defined at all
Pattern.compile("(.)|\\1"); // Noncompliant, group 1 and the back reference are in different branches
Pattern.compile("(?<x>.)|\\k<x>"); // Noncompliant, group x and the back reference are in different branches
```

合规解决方案

```
Pattern.compile("(.)\\1");
Pattern.compile("(?<x>.)\\k<x>");
```

## 53.Blocks 应该在“private final”字段上同步

Blocks should be synchronized on "private final" fields

对类字段进行同步并不是对字段本身进行同步，而是对分配给它的对象进行同步。因此，对非`final` 字段进行同步使得当线程处于对旧值进行同步的块中时，字段的值可以更改。这将允许对新值进行同步的第二个线程同时进入该块。

对于参数同步，情况非常相似；两个并行运行该方法的不同线程可以将两个不同的对象实例作为参数传递给该方法，从而完全破坏同步。

不合规代码示例

```
private String color = "red";

private void doSomething(){
  synchronized(color) {  // Noncompliant; lock is actually on object instance "red" referred to by the color variable
    //...
    color = "green"; // other threads now allowed into this block
    // ...
  }
  synchronized(new Object()) { // Noncompliant this is a no-op.
     // ...
  }
}
```

合规解决方案

```
private String color = "red";
private final Object lockObj = new Object();

private void doSomething(){
  synchronized(lockObj) {
    //...
    color = "green";
    // ...
  }
}
```

## 54.Boxing 和unboxing不应立即逆转

Boxing and unboxing should not be immediately reversed

装箱是将原始值放入类似对象的过程，例如创建一个对象`Integer`来保存`int` 值。拆箱是从此类对象中检索原始值的过程。

由于原始值在装箱和拆箱过程中不会发生变化，因此在不需要时执行任何操作都是没有意义的。这也适用于自动装箱和自动拆箱（当 Java 为您隐式处理原始/对象转换时）。

不合规代码示例

```
public void examineInt(int a) {
  //...
}

public void examineInteger(Integer a) {
  // ...
}

public void func() {
  int i = 0;
  Integer iger1 = Integer.valueOf(0);
  double d = 1.0;

  int dIntValue = new Double(d).intValue(); // Noncompliant

  examineInt(new Integer(i).intValue()); // Noncompliant; explicit box/unbox
  examineInt(Integer.valueOf(i));  // Noncompliant; boxed int will be auto-unboxed

  examineInteger(i); // Compliant; value is boxed but not then unboxed
  examineInteger(iger1.intValue()); // Noncompliant; unboxed int will be autoboxed

  Integer iger2 = new Integer(iger1); // Noncompliant; unnecessary unboxing, value can be reused
}
```

合规解决方案

```
public void examineInt(int a) {
  //...
}

public void examineInteger(Integer a) {
  // ...
}

public void func() {
  int i = 0;
  Integer iger1 = Integer.valueOf(0);
  double d = 1.0;

  int dIntValue = (int) d;

  examineInt(i);

  examineInteger(i);
  examineInteger(iger1);
}
```

## 55.不区分大小写的 Unicode 正则表达式应启用“UNICODE_CASE”标志

Case insensitive Unicode regular expressions should enable the "UNICODE_CASE" flag

默认情况下，不区分大小写仅影响 ASCII 范围内的字母。可以通过将`Pattern.UNICODE_CASE`或 `Pattern.UNICODE_CHARACTER_CLASS`作为参数传递给正则表达式`Pattern.compile`或在正则表达式中使用`(?u)`或来更改此设置。`(?U)`

如果不这样做，涉及非 ASCII 字母的正则表达式仍会将这些字母视为区分大小写。

不合规代码示例

```
Pattern.compile("söme pättern", Pattern.CASE_INSENSITIVE);
str.matches("(?i)söme pättern");
str.matches("(?i:söme) pättern");
```

合规解决方案

```
Pattern.compile("söme pättern", Pattern.CASE_INSENSITIVE | Pattern.UNICODE_CASE);
str.matches("(?iu)söme pättern");
str.matches("(?iu:söme) pättern");

// UNICODE_CHARACTER_CLASS implies UNICODE_CASE
Pattern.compile("söme pättern", Pattern.CASE_INSENSITIVE | Pattern.UNICODE_CHARACTER_CLASS);
str.matches("(?iU)söme pättern");
str.matches("(?iU:söme) pättern");
```

## 56.以父类方法命名的子类方法应该被覆盖

Child class methods named for parent class methods should be overrides

当子类中的方法与父类中的方法具有相同的签名时，它被假定为重写。但是，在以下情况下情况并非如此：

- 父类方法是`static`，子类方法不是。
- 子方法的参数或返回类型与父方法位于不同的包中。
- 父类方法是`private`。

通常，这些事情都是无意中发生的；忽略了私有父类方法、`static`忽略了父类声明中的关键字，或者在子类中导入了错误的类。但如果真正想要的是让子类方法有所不同，那么应该重命名该方法以防止混淆。

不合规代码示例

```
// Parent.java
import computer.Pear;
public class Parent {

  public void doSomething(Pear p) {
    //,,,
  }

  public static void doSomethingElse() {
    //...
  }
}

// Child.java
import fruit.Pear;
public class Child extends Parent {

  public void doSomething(Pear p) {  // Noncompliant; this is not an override
    // ...
  }


  public void doSomethingElse() {  // Noncompliant; parent method is static
    //...
  }
}
```

合规解决方案

```
// Parent.java
import computer.Pear;
public class Parent {

  public void doSomething(Pear p) {
    //,,,
  }

  public static void doSomethingElse() {
    //...
  }
}

// Child.java
import computer.Pear;  // import corrected
public class Child extends Parent {

  public void doSomething(Pear p) {  // true override (see import)
    //,,,
  }

  public static void doSomethingElse() {
    //...
  }
}
```

## 57.扩展 java.lang.Thread 的类应该重写“run”方法

Classes extending java.lang.Thread should override the "run" method

根据 Java API 文档：

> 有两种方法可以创建新的执行线程。一种是将一个类声明为 Thread 的子类。此子类应重写 Thread 类的 run 方法。然后可以分配并启动子类的实例……
>
> 创建线程的另一种方法是声明一个实现 Runnable 接口的类。然后该类实现 run 方法。然后可以分配该类的一个实例，在创建 Thread 时将其作为参数传递，然后启动该实例。

根据定义，扩展 Thread 类而不覆盖`run`方法是没有意义的，并且意味着该类的契约 `Thread`不太被理解。

不合规代码示例

```
public class MyRunner extends Thread { // Noncompliant; run method not overridden

  public void doSometing() {...}
}
```

例外

如果`run()`在扩展的类中没有被覆盖`Thread`，则意味着启动线程实际上将调用 `Thread.run()`。但是，`Thread.run()`如果没有输入目标，则不执行任何操作。因此，如果扩展的类在其构造函数中调用具有适当目标的构造函数，`Runnable`则规则将忽略它们。`Thread``super(...)``Runnable`

```
class MyThread extends Thread { // Compliant - calling super constructor with a Runnable
  MyThread(Runnable target) {
    super(target); // calling super constructor with a Runnable, which will be used for when Thread.run() is executed
    // ...
  }
}
```

## 58.不应通过名称来比较类

Classes should not be compared by name

类名不要求唯一，只要求在包内唯一。因此，尝试根据类名确定对象的类型是一种充满危险的做法。其中一个危险是，恶意用户将发送与受信任类同名的对象，从而获得受信任的访问权限。

相反，应该使用`instanceof`运算符或`Class.isAssignableFrom()`方法来检查对象的底层类型。

不合规代码示例

```
package computer;
class Pear extends Laptop { ... }

package food;
class Pear extends Fruit { ... }

class Store {

  public boolean hasSellByDate(Object item) {
    if ("Pear".equals(item.getClass().getSimpleName())) {  // Noncompliant
      return true;  // Results in throwing away week-old computers
    }
    return false;
  }

  public boolean isList(Class<T> valueClass) {
    if (List.class.getName().equals(valueClass.getName())) {  // Noncompliant
      return true;
    }
    return false;
  }
}
```

合规解决方案

```
class Store {

  public boolean hasSellByDate(Object item) {
    if (item instanceof food.Pear) {
      return true;
    }
    return false;
  }

  public boolean isList(Class<T> valueClass) {
    if (valueClass.isAssignableFrom(List.class)) {
      return true;
    }
    return false;
  }
}
```

## 59.集合大小和数组长度的比较应该有意义

Collection sizes and array length comparisons should make sense

集合的大小和数组的长度始终大于或等于零。因此，测试大小或长度是否大于或等于零是没有意义的，因为结果始终是`true`。同样，测试它是否小于零将始终返回 `false`。也许意图是检查集合或数组是否为空。

不合规代码示例

```
if (myList.size() >= 0) { ... }

if (myList.size() < 0) { ... }

boolean result = myArray.length >= 0;

if (0 > myArray.length) { ... }
```

合规解决方案

```
if (!myList.isEmpty()) { ... }

if (myArray.length >= 42) { ... }
```

## 60.集合不应作为参数传递给其自己的方法

Collections should not be passed as arguments to their own methods

将集合作为参数传递给集合自己的方法要么是错误（本来是想要传递其他参数），要么就是无意义的代码。

此外，由于某些方法要求参数在执行期间保持不变，因此将集合传递给自身可能会导致未定义的行为。

不合规代码示例

```
List <Object> objs = new ArrayList<Object>();
objs.add("Hello");

objs.add(objs); // Noncompliant; StackOverflowException if objs.hashCode() called
objs.addAll(objs); // Noncompliant; behavior undefined
objs.containsAll(objs); // Noncompliant; always true
objs.removeAll(objs); // Noncompliant; confusing. Use clear() instead
objs.retainAll(objs); // Noncompliant; NOOP
```

## 61.有条件执行的代码应该是可访问的 

Conditionally executed code should be reachable

条件表达式总是`true`或`false`可能导致死代码。此类代码总是有缺陷，不应在生产中使用。

不合规代码示例

```
a = false;
if (a) { // Noncompliant
  doSomething(); // never executed
}

if (!a || b) { // Noncompliant; "!a" is always "true", "b" is never evaluated
  doSomething();
} else {
  doSomethingElse(); // never executed
}
```

- 例外

  在以下任一情况下，此规则都不会引起问题：

  - 当条件是单一时`final boolean`

```
final boolean debug = false;
//...
if (debug) {
  // Print something
}
```

- 当条件是字面上`true`或时`false`。

```
if (true) {
  // do something
}
```

## 62.已使用的Stream pipelines不应重复使用

Consumed Stream pipelines should not be reused

Stream pipelines操作分为中间操作和终止操作，并组合起来形成流管道，终止操作执行后，流管道即被视为消耗，不可再次使用，这样的重复使用会产生意想不到的结果。

不合规代码示例

```
Stream<Widget> pipeline = widgets.stream().filter(b -> b.getColor() == RED);
int sum1 = pipeline.sum();
int sum2 = pipeline.mapToInt(b -> b.getWeight()).sum(); // Noncompliant
```

## 63.自定义序列化方法签名应满足要求

Custom serialization method signatures should meet requirements

类的编写者`Serializable`可以选择让 Java 的自动机制处理序列化和反序列化，也可以选择通过实现特定方法自己处理。但是，如果这些方法的签名与预期不完全一致，它们将被忽略，并重新启用默认序列化机制。

不合规代码示例

```
public class Watermelon implements Serializable {
  // ...
  void writeObject(java.io.ObjectOutputStream out)// Noncompliant; not private
        throws IOException
  {...}

  private void readObject(java.io.ObjectInputStream in)
  {...}

  public void readObjectNoData()  // Noncompliant; not private
  {...}

  static Object readResolve() throws ObjectStreamException  // Noncompliant; this method may have any access modifier, may not be static

  Watermelon writeReplace() throws ObjectStreamException // Noncompliant; this method may have any access modifier, but must return Object
  {...}
}
```

合规解决方案

```
public class Watermelon implements Serializable {
  // ...
  private void writeObject(java.io.ObjectOutputStream out)
        throws IOException
  {...}

  private void readObject(java.io.ObjectInputStream in)
        throws IOException, ClassNotFoundException
  {...}

  private void readObjectNoData()
        throws ObjectStreamException
  {...}

  protected Object readResolve() throws ObjectStreamException
  {...}

  private Object writeReplace() throws ObjectStreamException
  {...}
```

## 64.DateTimeFormatters 不应使用不匹配的年份和周数

DateTimeFormatters should not use mismatched year and week numbers

`DateTimeFormatter`使用时间字段创建时`WeekFields.weekBasedYear()`，新的一年开始时（要格式化的日期位于连续两年共享的一周内）得到的年份数字可能会偏差 1。

将此年份数字与不兼容的周时间字段结合使用会产生与前一年的第一周混淆的结果。

相反，当与周时间字段配对时，基于周的年份应该仅与基于周的年份时间字段的周一起使用 `WeekFields.weekOfWeekBasedYear()`。

或者，时间字段`ChronoField.ALIGNED_WEEK_OF_YEAR`可以与常规年份一起使用（但不是基于周的年份）。

不合规代码示例

```
new DateTimeFormatterBuilder()
      .appendValue(ChronoField.YEAR, 4) // Noncompliant: using week of week-based year with regular year
      .appendLiteral('-')
      .appendValue(WeekFields.ISO.weekOfWeekBasedYear(), 2)
      .toFormatter();

new DateTimeFormatterBuilder()
      .appendValue(ChronoField.YEAR_OF_ERA, 4) // Noncompliant: using week of week-based year with regular year
      .appendLiteral('-')
      .appendValue(WeekFields.ISO.weekOfWeekBasedYear(), 2)
      .toFormatter();

new DateTimeFormatterBuilder()
      .appendValue(WeekFields.ISO.weekBasedYear(), 4) // Noncompliant: using aligned week of year with week-based year
      .appendLiteral('-')
      .appendValue(ChronoField.ALIGNED_WEEK_OF_YEAR, 2)
      .toFormatter();
```

这里，前两个格式化程序会错误地将 2016 年 1 月 1 日格式化为“2016-53”，而最后一个格式化程序会将其格式化为“2015-01”

合规解决方案

```
new DateTimeFormatterBuilder()
      .appendValue(WeekFields.ISO.weekBasedYear(), 4)
      .appendLiteral('-')
      .appendValue(WeekFields.ISO.weekOfWeekBasedYear(), 2)
      .toFormatter();

new DateTimeFormatterBuilder()
      .appendValue(ChronoField.YEAR, 4)
      .appendLiteral('-')
      .appendValue(ChronoField.ALIGNED_WEEK_OF_YEAR, 2)
      .toFormatter();

new DateTimeFormatterBuilder()
      .appendValue(ChronoField.YEAR_OF_ERA, 4)
      .appendLiteral('-')
      .appendValue(ChronoField.ALIGNED_WEEK_OF_YEAR, 2)
      .toFormatter();
```

这里，第一个格式化程序会将 2016 年 1 月 1 日格式化为“2015-53”，而后两个格式化程序将生成“2016-01”，这两个格式都是正确的，具体取决于您如何计算周数。

例外

当基于周的年份不与周时间字段结合使用时，不会引发任何问题。

类似地，如果没有将基于周的年份的周与年份时间字段结合使用，也不会引发任何问题。

## 65.不同的原始包装器不应与三元运算符一起使用，除非进行显式转换

Dissimilar primitive wrappers should not be used with the ternary operator without explicit casting

如果在三元运算符（例如 ）中使用包装的原始值（例如`Integers`和） ，则两个值将被拆箱并强制转换为通用类型，这可能会导致意外结果。为避免这种情况，请添加显式转换为兼容类型。`Floats``a?b:c`

不合规代码示例

```
Integer i = 123456789;
Float f = 1.0f;
Number n = condition ? i : f;  // Noncompliant; i is coerced to float. n = 1.23456792E8
```

合规解决方案

```
Integer i = 123456789;
Float f = 1.0f;
Number n = condition ? (Number) i : f;  // n = 123456789
```

## 66.不应使用双括号初始化

Double Brace Initialization should not be used

由于双括号初始化 (DBI) 会创建一个匿名类，并引用其所属对象的实例，因此如果该匿名内部类被其他对象返回并持有，则使用该类可能会导致内存泄漏。即使没有泄漏，DBI 也非常晦涩难懂，必定会让大多数维护人员感到困惑。

对于集合，请使用`Arrays.asList`，或者将每个项目直接明确地添加到集合中。

不合规代码示例

```
Map source = new HashMap(){{ // Noncompliant
    put("firstName", "John");
    put("lastName", "Smith");
}};
```

合规解决方案

```
Map source = new HashMap();
// ...
source.put("firstName", "John");
source.put("lastName", "Smith");
// ...
```

## 67.不应使用双重检查锁定

Double-checked locking should not be used

双重检查锁定是一种在进入块之前和之后检查延迟初始化对象的状态`synchronized`以确定是否初始化该对象的做法。

`float`如果没有对或之外的任何可变实例进行额外的同步，它就无法以独立于平台的方式可靠地工作 `int`。对任何其他类型的原始或可变对象的延迟初始化使用双重检查锁定可能会导致第二个线程在第一个线程仍在创建未初始化或部分初始化的成员时使用未初始化或部分初始化的成员，并导致程序崩溃。

有多种方法可以解决这个问题。最简单的方法是根本不使用双重检查锁定，而是同步整个方法。在早期版本的 JVM 中，出于性能原因，通常不建议同步整个方法。但`synchronized` 在较新的 JVM 中，性能已经大大提高，因此这现在是一种首选解决方案。如果您希望`synchronized`完全避免使用，则可以使用内部`static class`来保存引用。内部静态类保证延迟加载。

不合规代码示例

```
@NotThreadSafe
public class DoubleCheckedLocking {
    private static Resource resource;

    public static Resource getInstance() {
        if (resource == null) {
            synchronized (DoubleCheckedLocking.class) {
                if (resource == null)
                    resource = new Resource();
            }
        }
        return resource;
    }

    static class Resource {

    }
}
```

合规解决方案

```
@ThreadSafe
public class SafeLazyInitialization {
    private static Resource resource;

    public static synchronized Resource getInstance() {
        if (resource == null)
            resource = new Resource();
        return resource;
    }

    static class Resource {
    }
}
```

带内部静态支架:

```
@ThreadSafe
public class ResourceFactory {
    private static class ResourceHolder {
        public static Resource resource = new Resource(); // This will be lazily initialised
    }

    public static Resource getResource() {
        return ResourceFactory.ResourceHolder.resource;
    }

    static class Resource {
    }
}
```

使用"volatile":

```
class ResourceFactory {
  private volatile Resource resource;

  public Resource getResource() {
    Resource localResource = resource;
    if (localResource == null) {
      synchronized (this) {
        localResource = resource;
        if (localResource == null) {
          resource = localResource = new Resource();
        }
      }
    }
    return localResource;
  }

  static class Resource {
  }
}
```

## 68.包含数组字段的记录应重写 Equals 方法

Equals method should be overridden in records containing array fields

在记录中，该方法的默认行为`equals()`是通过字段值检查相等性。这对于原始字段或类型覆盖的字段非常有效`equals()`，但对于数组字段，此行为无法按预期工作。

默认情况下，数组字段通过其引用进行比较，并且高度推荐使用覆盖来实现深度相等性检查。和方法`equals()`也适用相同的策略。`hashcode()``toString()`

如果记录类具有数组字段且未覆盖`equals()`、`hashcode()`或 `toString()`方法，则此规则会报告问题。

不合规代码示例

```
record Person(String[] names, int age) {} // Noncompliant
```

合规解决方案

```
record Person(String[] names, int age) {
    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Person person = (Person) o;
        return age == person.age && Arrays.equals(names, person.names);
    }

    @Override
    public int hashCode() {
        int result = Objects.hash(age);
        result = 31 * result + Arrays.hashCode(names);
        return result;
    }

    @Override
    public String toString() {
        return "Person{" +
                "names=" + Arrays.toString(names) +
                ", age=" + age +
                '}';
    }
}
```

## 69.不应在未抛出的情况下创建异常

例外 should not be created without being thrown

在没有真正抛出它的情况下创建一个新的`Throwable`是无用的，并且可能是由于错误造成的。

不合规代码示例

```
if (x < 0)
  new IllegalArgumentException("x must be nonnegative");
```

合规解决方案

```
if (x < 0)
  throw new IllegalArgumentException("x must be nonnegative");
```

## 70.“assert”中使用的表达式不应产生副作用

Expressions used in "assert" should not produce side effects

由于`assert`语句默认不会执行（必须使用 JVM 标志启用它们），因此开发人员绝不应该依赖它们的执行来评估正确程序功能所需的任何逻辑。

不合规代码示例

```
assert myList.remove(myList.get(0));  // Noncompliant
```

合规解决方案

```
boolean removed = myList.remove(myList.get(0));
assert removed;
```

## 71.以追加模式打开的文件不应与 ObjectOutputStream 一起使用

Files opened in append mode should not be used with ObjectOutputStream

`ObjectOutputStream`s 用于序列化，an`ObjectOutputStream`写入的第一件事是序列化流标头。此标头应在每个文件的开头出现一次。将以追加模式打开的文件传递给构造函数`ObjectOutputStream` ，序列化流标头将添加到文件末尾，然后再追加对象。

当您尝试从文件中读取对象时，只有第一个对象会被成功读取， `StreamCorruptedException`之后将会抛出一个。

不合规代码示例

```
FileOutputStream fos = new FileOutputStream (fileName , true);  // fos opened in append mode
ObjectOutputStream out = new ObjectOutputStream(fos);  // Noncompliant
```

合规解决方案

```
FileOutputStream fos = new FileOutputStream (fileName);
ObjectOutputStream out = new ObjectOutputStream(fos);
```

## 72.Getter 和 Setter 应该访问预期的字段

Getters and setters should access the expected fields

Getter 和 Setter 提供了一种强制封装的方法，即提供`public`可控制字段访问的方法 `private`。然而，在具有多个字段的类中，使用复制和粘贴来快速创建所需的 getter 和 setter 并不罕见，这可能会导致 getter 或 setter 访问错误的字段。

在下列任一情况下，此规则都会引发问题：

- 设置器不会更新具有相应名称的字段。
- Getter 无法访问具有相应名称的字段。

不合规代码示例

```
class A {
  private int x;
  private int y;

  public void setX(int val) { // Noncompliant: field 'x' is not updated
    this.y = val;
  }

  public int getY() { // Noncompliant: field 'y' is not used in the return value
    return this.x;
  }
}
```

合规解决方案

```
class A {
  private int x;
  private int y;

  public void setX(int val) {
    this.x = val;
  }

  public int getY() {
    return this.y;
  }
}
```

## 73.Getter 和 Setter 应该成对同步

Getters and setters should be synchronized in pairs

当 getter/setter 对的一部分是时，`synchronized`另一部分也应该如此。如果无法同步一对的两侧，则可能导致运行时行为不一致，因为调用者访问的方法状态不一致。

当 getter/setter 对中的方法或一个方法的内容同步，而另一个方法没有同步时，此规则会引发问题。

不合规代码示例

```
public class Person {
  String name;
  int age;

  public synchronized void setName(String name) {
    this.name = name;
  }

  public String getName() {  // Noncompliant
    return this.name;
  }

  public void setAge(int age) {  // Noncompliant
    this.age = age;
  }

  public int getAge() {
    synchronized (this) {
      return this.age;
    }
  }
}
```

合规解决方案

```
public class Person {
  String name;
  int age;

  public synchronized void setName(String name) {
    this.name = name;
  }

  public synchronized String getName() {
    return this.name;
  }

  public void setAge(int age) {
    synchronized (this) {
      this.age = age;
   }
  }

  public int getAge() {
    synchronized (this) {
      return this.age;
    }
  }
}
```

## 74.二元运算符的两边不应使用相同的表达式

Identical expressions should not be used on both sides of a binary operator

在二元运算符的两边使用相同的值几乎总是一个错误。对于逻辑运算符，这要么是复制/粘贴错误，因此是一个错误，要么就是浪费代码，应该简化。对于位运算符和大多数二元数学运算符，在运算符的两边使用相同的值会产生可预测的结果，应该简化。

不合规代码示例

```
if ( a == a ) { // always true
  doZ();
}
if ( a != a ) { // always false
  doY();
}
if ( a == b && a == b ) { // if the first one is true, the second one is too
  doX();
}
if ( a == b || a == b ) { // if the first one is true, the second one is too
  doW();
}

int j = 5 / 5; //always 1
int k = 5 - 5; //always 0

c.equals(c); //always true
```

例外

- This rule ignores `*`, `+`, and `=`.
- The specific case of testing a floating point value against itself is a valid test for `NaN` and is therefore ignored.
- Similarly, left-shifting 1 onto 1 is common in the construction of bit masks, and is ignored.

```
float f;
if(f != f) { //test for NaN value
  System.out.println("f is NaN");
}

int i = 1 << 1; // Compliant
int j = a << a; // Noncompliant
```

## 75.Inappropriate "Collection" calls should not be made

Inappropriate "Collection" calls should not be made

API`java.util.Collection`具有接受`Object`诸如`Collection.remove(Object o)`、 和 等参数的方法`Collection.contains(Object o)`。当提供给这些方法的对象的实际类型与实例化上声明的类型不一致时`Collection`，这些方法将始终返回`false`或`null`。这很可能是无意的，并且隐藏了设计问题。

当以下 API 的参数类型与用于声明的类型无关时，此规则会引发问题`Collection` ：

- `Collection.remove(Object o)`
- `Collection.removeAll(Collection<?>)`
- `Collection.contains(Object o)`
- `List.indexOf(Object o)`
- `List.lastIndexOf(Object o)`
- `Map.containsKey(Object key)`
- `Map.containsValue(Object value)`
- `Map.get(Object key)`
- `Map.getOrDefault(Object key, V defaultValue)`
- `Map.remove(Object key)`
- `Map.remove(Object key, Object value)`

不合规代码示例

```
public class S2175 {

  public static void main(String[] args) {
    String foo = "42";
    Map<Integer, Object> map = new HashMap<>();
    map.remove(foo); // Noncompliant; will return 'null' for sure because 'map' is handling only Integer keys

    // ...

    List<String> list = new ArrayList<String>();
    Integer integer = Integer.valueOf(1);
    if (list.contains(integer)) { // Noncompliant; always false.
      list.remove(integer); // Noncompliant; list.add(integer) doesn't compile, so this will always return 'false'
    }
  }

}
```

## 76.不应使用不适当的正则表达式

Inappropriate regular expressions should not be used

正则表达式功能强大但又很棘手，即使是长期使用它们的人也会犯错误。

以下内容不应用作正则表达式：

- `.`- 匹配任意单个字符。用于 时`replaceAll`，它匹配*所有内容*
- `|`- 通常用作选项分隔符。单独使用时，它匹配字符之间的空格
- `File.separator`- 匹配特定于平台的文件路径分隔符。在 Windows 上，这将被视为转义字符

不合规代码示例

```
String str = "/File|Name.txt";

String clean = str.replaceAll(".",""); // Noncompliant; probably meant to remove only dot chars, but returns an empty string
String clean2 = str.replaceAll("|","_"); // Noncompliant; yields _/_F_i_l_e_|_N_a_m_e_._t_x_t_
String clean3 = str.replaceAll(File.separator,""); // Noncompliant; exception on Windows

String clean4 = str.replaceFirst(".",""); // Noncompliant;
String clean5 = str.replaceFirst("|","_"); // Noncompliant;
String clean6 = str.replaceFirst(File.separator,""); // Noncompliant;
```

## 77.InputSteam.read() 实现不应返回有符号字节

InputSteam.read() implementation should not return a signed byte

根据 Java 文档，该`InputSteam.read()`方法的任何实现都应该从输入流中读取下一个数据字节。值字节必须在`int`0 到 255 范围内。如果由于已到达流末尾而没有可用的字节，则返回值 -1。

但在 Java 中，`byte`原始数据类型是 8 位有符号二进制补码整数。它的最小值为 -128，最大值为 127。因此，根据约定，`InputSteam.read()`方法的实现永远不应直接返回`byte` 原始数据类型。必须先通过应用位掩码将其转换为无符号字节。

不合规代码示例

```
@Override
public int read() throws IOException {
  if (pos == buffer.length()) {
    return -1;
  }
  return buffer.getByte(pos++); // Noncompliant, a signed byte value is returned
}
```

合规解决方案

```
@Override
public int read() throws IOException {
  if (pos == buffer.length()) {
    return -1;
  }
  return buffer.getByte(pos++) & 0xFF; // The 0xFF bitmask is applied
}
```

## 78.Intermediate Stream方法不应该被闲置

Intermediate Stream methods should not be left unused

流操作有两种类型：中间操作（返回另一个流）和终端操作（返回流以外的内容）。中间操作是惰性的，这意味着除非对其结果执行终端流操作，否则它们实际上不会执行。因此，如果中间流操作的结果未提供给终端操作，则它没有任何用处，这几乎肯定会出错。

不合规代码示例

```
widgets.stream().filter(b -> b.getColor() == RED); // Noncompliant
```

合规解决方案

```
int sum = widgets.stream()
                      .filter(b -> b.getColor() == RED)
                      .mapToInt(b -> b.getWeight())
                      .sum();
Stream<Widget> pipeline = widgets.stream()
                                 .filter(b -> b.getColor() == GREEN)
                                 .mapToInt(b -> b.getWeight());
sum = pipeline.sum();
```

## 79.整数和长整数的移动量不应为零，也不应超过其位数-1

Ints and longs should not be shifted by zero or more than their number of bits-1

由于 an`int`是 32 位变量，移位超过 +/-31 的情况在最好的情况下会造成混淆，在最坏的情况下则会导致错误。当运行时移位 32 位整数时，它会使用移位计数操作数的最低 5 位。换句话说，将 an 移位`int`32 与将其移位 0 相同，而将其移位 33 与将其移位 1 相同。

类似地，当移位 64 位整数时，运行时使用移位计数操作数的最低 6 位，移位`long`64 与移位 0 相同，移位 65 与移位 1 相同。

不合规代码示例

```
public int shift(int a) {
  int x = a >> 32; // Noncompliant
  return a << 48;  // Noncompliant
}
```

合规解决方案

```
public int shift(int a) {
  int x = a >> 31;
  return a << 16;
}
```

- 例外

  当明显是出于美观原因而进行零移位时，此规则不会引起问题：

  - 当移位的值是文字时。
  - 当前一行或后一行的相同位置有类似的移位时。例如：

```
bytes[loc+0] = (byte)(value >> 8);
bytes[loc+1] = (byte)(value >> 0);
```

## 80.不应使用无效的“日期”值

Invalid "Date" values should not be used

字段的有效值范围是以`Date`0 还是 1 开头因字段而异。例如，月份从 0 开始，月份日期从 1 开始。输入超出有效范围的日期值，日期将滚动，不会出现错误或异常。例如，输入月份 12，您将获得次年 1 月。

此规则检查与`java.util.Date`、`java.sql.Date`和 一起使用的错误值`java.util.Calendar`。具体来说，就是有效范围之外的值：

|    场地    | 有效的 |
| :--------: | :----: |
|     月     |  0-11  |
| 日期（天） |  0-31  |
|    小时    |  0-23  |
|    分钟    |  0-60  |
|    第二    |  0-61  |

请注意，此规则不检查无效的闰年、闰秒（秒 = 61）或月份第 31 天的无效使用。

不合规代码示例

```
Date d = new Date();
d.setDate(25);
d.setYear(2014);
d.setMonth(12);  // Noncompliant; rolls d into the next year

Calendar c = new GregorianCalendar(2014, 12, 25);  // Noncompliant
if (c.get(Calendar.MONTH) == 12) {  // Noncompliant; invalid comparison
  // ...
}
```

合规解决方案

```
Date d = new Date();
d.setDate(25);
d.setYear(2014);
d.setMonth(11);

Calendar c = new Gregorian Calendar(2014, 11, 25);
if (c.get(Calendar.MONTH) == 11) {
  // ...
}
```

## 81.跳转语句不应该出现在“finally”块中

Jump statements should not occur in "finally" blocks

使用块中的、、等`return`可以`break`抑制在或块中引发的任何未处理的传播。`throw``finally``Throwable``try``catch`

```
break`当跳转语句（ 、、、`continue`和`return`）强制控制流离开块时`throw`， 此规则会引发问题。`goto``finally
```

不合规代码示例

```
public static void main(String[] args) {
  try {
    doSomethingWhichThrowsException();
    System.out.println("OK");   // incorrect "OK" message is printed
  } catch (RuntimeException e) {
    System.out.println("ERROR");  // this message is not shown
  }
}

public static void doSomethingWhichThrowsException() {
  try {
    throw new RuntimeException();
  } finally {
    for (int i = 0; i < 10; i ++) {
      //...
      if (q == i) {
        break; // ignored
      }
    }

    /* ... */
    return;      // Noncompliant - prevents the RuntimeException from being propagated
  }
}
```

合规解决方案

```
public static void main(String[] args) {
  try {
    doSomethingWhichThrowsException();
    System.out.println("OK");
  } catch (RuntimeException e) {
    System.out.println("ERROR");  // "ERROR" is printed as expected
  }
}

public static void doSomethingWhichThrowsException() {
  try {
    throw new RuntimeException();
  } finally {
    for (int i = 0; i < 10; i ++) {
      //...
      if (q == i) {
        break; // ignored
      }
    }

    /* ... */
  }
}
```

## 82.JUnit5 内部测试类应该用 @Nested 注释

如果未使用 进行注释`@Nested`，则包含一些测试的内部类将永远不会在测试执行期间执行。虽然您仍然可以在 IDE 中手动运行其测试，但在构建期间不会发生这种情况。相比之下，包含一些测试的静态嵌套类不应使用 进行注释`@Nested`，JUnit5 将不会与其封闭类的实例共享设置和状态。

该规则引发了包含 JUnit5 测试方法的内部类和静态嵌套类的注释使用错误的问题`@Nested` 。

注意：此规则不会检查 JUnit 5 正在运行的上下文（例如 Maven Surefire 插件）是否正确配置为执行静态嵌套类，使用默认配置则不会出现这种情况。

不合规代码示例

```
import org.junit.jupiter.api.Test;

class MyJunit5Test {
  @Test
  void test() { /* ... */ }

  class InnerClassTest { // Noncompliant, missing @Nested annotation
    @Test
    void test() { /* ... */ }
  }

  @Nested
  static class StaticNestedClassTest { // Noncompliant, invalid usage of @Nested annotation
    @Test
    void test() { /* ... */ }
  }
}
```

合规解决方案

```
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Nested;

class MyJunit5Test {
  @Test
  void test() { /* ... */ }

  @Nested
  class InnerClassTest {
    @Test
    void test() { /* ... */ }
  }

  static class StaticNestedClassTest {
    @Test
    void test() { /* ... */ }
  }
}
```

## 83.JUnit5 测试类和方法不应被忽略

JUnit5 test classes and methods should not be silently ignored

JUnit5 对测试类和方法的可见性比 JUnit4 更宽容，JUnit4 要求所有内容都是公开的。JUnit5 支持默认包、公共和受保护的可见性，即使建议使用默认包可见性，这也提高了代码的可读性。

但是 JUnit5 会忽略任何警告：

- 私有类和私有方法
- 静态方法
- 方法返回一个值，但不是 TestFactory

不合规代码示例

```
import org.junit.jupiter.api.Test;

class MyClassTest {
  @Test
  private void test1() { // Noncompliant - ignored by JUnit5
    // ...
  }
  @Test
  static void test2() { // Noncompliant - ignored by JUnit5
    // ...
  }
  @Test
  boolean test3() { // Noncompliant - ignored by JUnit5
    // ...
  }
  @Nested
  private class MyNestedClass { // Noncompliant - ignored by JUnit5
    @Test
    void test() {
      // ...
    }
  }
}
```

合规解决方案

```
import org.junit.jupiter.api.Test;

class MyClassTest {
  @Test
  void test1() {
    // ...
  }
  @Test
  void test2() {
    // ...
  }
  @Test
  void test3() {
    // ...
  }
  @Nested
  class MyNestedClass {
    @Test
    void test() {
      // ...
    }
  }
}
```

## 84.应在所有路径上释放锁

Locks should be released on all paths

如果在某个方法内获取并释放了锁，那么必须沿着该方法的所有执行路径释放该锁。

如果不这样做，将会向方法的调用者暴露条件锁定逻辑，从而容易出现死锁。

不合规代码示例

```
public class MyClass {
  public void doSomething() {
    Lock lock = new Lock();
    lock.lock(); // Noncompliant
    if (isInitialized()) {
      // ...
      lock.unlock();
    }
  }
}
```

合规解决方案

```
public class MyClass {
  public void doSomething() {
    Lock lock = new Lock();
    if (isInitialized()) {
      lock.lock();
      // ...
      lock.unlock();
    }
  }
}
```

## 85.循环条件至少应为真一次

Loop conditions should be true at least once

如果`for`循环条件在第一次循环迭代之前为假，则循环将永远不会执行。此类循环几乎总是错误，尤其是当初始值和停止条件是硬编码时。

不合规代码示例

```
for (int i = 10; i < 10; i++) { // 不合规
  // ...
```

## 86.循环不应该是无限的

Loops should not be infinite

无限循环是指程序运行时永远不会结束的循环，也就是说，您必须终止程序才能退出循环。无论是通过满足循环的结束条件还是通过`break`，每个循环都应该有一个结束条件。

不合规代码示例

```
for (;;) {  // Noncompliant; end condition omitted
  // ...
}

int j;
while (true) { // Noncompliant; end condition omitted
  j++;
}

int k;
boolean b = true;
while (b) { // Noncompliant; b never written to in loop
  k++;
}
```

合规解决方案

```
int j;
while (true) { // reachable end condition added
  j++;
  if (j  == Integer.MIN_VALUE) {  // true at Integer.MAX_VALUE +1
    break;
  }
}

int k;
boolean b = true;
while (b) {
  k++;
  b = k < Integer.MAX_VALUE;
}
```

## 87.最多只有一次迭代的循环应该重构

Loops with at most one iteration should be refactored

最多迭代一次的循环相当于使用语句`if`有条件地执行一段代码。没有开发人员会期望找到这样的循环语句用法。如果作者的初衷真的是有条件地执行一段代码，那么 `if`应该使用语句。

最糟糕的是，这不是作者的初衷，因此应该修复循环主体，以更合适的方式使用嵌套的`return`、 `break`或语句。`throw`

不合规代码示例

```
for (int i = 0; i < 10; i++) { // noncompliant, loop only executes once
  printf("i is %d", i);
  break;
}
...
for (int i = 0; i < 10; i++) { // noncompliant, loop only executes once
  if (i == x) {
    break;
  } else {
    printf("i is %d", i);
    return;
  }
}
```

合规解决方案

```
for (int i = 0; i < 10; i++) {
  printf("i is %d", i);
}
...
for (int i = 0; i < 10; i++) {
  if (i == x) {
    break;
  } else {
    printf("i is %d", i);
  }
}
```

## 88.不应使用映射“computeIfAbsent()”和“computeIfPresent()”来添加“null”值。

Map "computeIfAbsent()" and "computeIfPresent()" should not be used to add "null" values.

Map [computeIfAbsent](https://docs.oracle.com/javase/8/docs/api/java/util/Map.html#computeIfAbsent-K-java.util.function.Function-) 和[computeIfPresent](https://docs.oracle.com/javase/8/docs/api/java/util/Map.html#computeIfPresent-K-java.util.function.BiFunction-)方法很方便，可以避免繁琐的过程，即检查某个键是否存在，然后添加条目。但是，当用于计算值的函数返回时`null`，该条目`key->null`将不会添加到 Map 中。此外，在 的情况下 `computeIfPresent`，如果键存在，则将删除该条目。因此，不应使用这些方法来有条件地添加具有空值的条目。应该使用传统方式。

`computeIfAbsent`当或`computeIfPresent`与 lambda 一起使用时，此规则会始终返回 null，从而引发问题。

不合规代码示例

```
map.computeIfAbsent(key, k -> null); // Noncompliant, the map will not contain an entry key->null.
map.computeIfPresent(key, (k, oldValue) -> null); // Noncompliant
```

合规解决方案

```
if (!map.containsKey(key)) {
    map.put(key, null);
}
if (map.containsKey(key)) {
    map.put(key, null);
}
```

## 89.不应无条件替换 Map 值

Map values should not be replaced unconditionally

如果某个值被保存在某个键或索引中，然后又被无条件地覆盖，则非常可疑。此类替换很可能是错误的。

不合规代码示例

```
letters.put("a", "Apple");
letters.put("a", "Boy");  // Noncompliant

towns[i] = "London";
towns[i] = "Chicago";  // Noncompliant
```

## 90.数学操作数应在赋值之前进行转换

Math operands should be cast before assignment

当对整数执行算术运算时，结果将始终为整数。您可以将该结果分配给`long`、 `double`或 ，`float`并进行自动类型转换，但由于以`int`或开头`long`，结果可能不是您所期望的。

例如，如果将`int`除法的结果赋值给浮点变量，则在赋值之前精度已经丢失。同样，如果将乘法的结果赋值给`long`，则在赋值之前可能已经溢出。

无论是哪种情况，结果都不会是预期的结果。相反，在进行运算之前，应将至少一个操作数强制转换或提升为最终类型。

不合规代码示例

```
float twoThirds = 2/3; // Noncompliant; int division. Yields 0.0
long millisInYear = 1_000*3_600*24*365; // Noncompliant; int multiplication. Yields 1471228928
long bigNum = Integer.MAX_VALUE + 2; // Noncompliant. Yields -2147483647
long bigNegNum =  Integer.MIN_VALUE-1; //Noncompliant, gives a positive result instead of a negative one.
Date myDate = new Date(seconds * 1_000); //Noncompliant, won't produce the expected result if seconds > 2_147_483
...
public long compute(int factor){
  return factor * 10_000;  //Noncompliant, won't produce the expected result if factor > 214_748
}

public float compute2(long factor){
  return factor / 123;  //Noncompliant, will be rounded to closest long integer
}
```

合规解决方案

```
float twoThirds = 2f/3; // 2 promoted to float. Yields 0.6666667
long millisInYear = 1_000L*3_600*24*365; // 1000 promoted to long. Yields 31_536_000_000
long bigNum = Integer.MAX_VALUE + 2L; // 2 promoted to long. Yields 2_147_483_649
long bigNegNum =  Integer.MIN_VALUE-1L; // Yields -2_147_483_649
Date myDate = new Date(seconds * 1_000L);
...
public long compute(int factor){
  return factor * 10_000L;
}

public float compute2(long factor){
  return factor / 123f;
}
```

or

```
float twoThirds = (float)2/3; // 2 cast to float
long millisInYear = (long)1_000*3_600*24*365; // 1_000 cast to long
long bigNum = (long)Integer.MAX_VALUE + 2;
long bigNegNum =  (long)Integer.MIN_VALUE-1;
Date myDate = new Date((long)seconds * 1_000);
...
public long compute(long factor){
  return factor * 10_000;
}

public float compute2(float factor){
  return factor / 123;
}
```

## 91.不应使用记录序列化期间忽略的成员

Members ignored during record serialization should not be used

在 Records 中，序列化的方式与普通的可序列化或可外部化类不同。记录对象的序列化表示将是一系列值（记录组件）。在记录的反序列化过程中，将读取组件流并构造组件。然后通过调用记录的规范构造函数并以组件值作为参数（或缺失参数的默认值）来重新创建记录对象。

此过程无法定制，因此在序列化和反序列化期间，记录类中任何特定于类的`writeObject`、`readObject`、`readObjectNoData`、 `writeExternal`和`readExternal`方法或`serialPersistentFields`字段都将被忽略。

但是，有一种方法可以替代`writeReplace`和中的序列化/反序列化对象`readResolve`。

```
writeObject`当、`readObject`、`readObjectNoData`、或 中`writeExternal`的 任何一个作为 Record 类的成员出现时，此规则会引发问题。`readExternal``serialPersistentFields
```

不合规代码示例

```
record Record() implements Serializable {
  @Serial
  private static final ObjectStreamField[] serialPersistentFields = new ObjectStreamField[0]; // Noncompliant
  @Serial
  private void writeObject(ObjectOutputStream out) throws IOException { // Noncompliant
    ...
  }
}
record Record() implements Externalizable {
  @Override
  public void writeExternal(ObjectOutput out) throws IOException { // Noncompliant
    ...
  }
  @Override
  public void readExternal(ObjectInput in) throws IOException, ClassNotFoundException { // Noncompliant
    ...
  }
}
```

合规解决方案

```
record Record() implements Serializable {}

record Record() implements Serializable {
  private Object writeReplace() throws ObjectStreamException {
    ...
  }
  private Object readResolve() throws ObjectStreamException {
    ...
  }
}
```

## 92.方法参数、捕获的异常和 foreach 变量的初始值不应被忽略

Method parameters, caught 例外 and foreach variables' initial values should not be ignored

虽然从技术上来说，在方法体内赋值给参数是正确的，但在读取参数值之前这样做很可能是错误的。相反，如果不将参数、捕获的异常和 foreach 参数的初始值视为`final`，则至少应在重新赋值之前读取它们。

不合规代码示例

```
public void doTheThing(String str, int i, List<String> strings) {
  str = Integer.toString(i); // Noncompliant

  for (String s : strings) {
    s = "hello world"; // Noncompliant
  }
}
```

## 93.不应在线程实例上调用方法“wait(...)”、“notify()”和“notifyAll()”

Methods "wait(...)", "notify()" and "notifyAll()" should not be called on Thread instances

方法`wait(...)`、`notify()`和在实例`notifyAll()`上可用`Thread`，但仅仅是因为 Java 中的所有类都扩展`Object`并因此自动继承这些方法。但是有两个很好的理由不在 上调用它们`Thread`：

- 在内部，JVM 依赖这些方法来改变线程的状态（`BLOCKED`，，`WAITING`...），因此调用它们会破坏 JVM 的行为。
- 不清楚（甚至原始程序员也不清楚）真正期望的是什么。例如，它是在等待线程的执行被暂停，还是在等待获取对象监视器？

不合规代码示例

```
Thread myThread = new Thread(new RunnableJob());
...
myThread.wait(2000);
```

## 94.方法不应命名为“tostring”、“hashcode”或“equal”

Methods should not be named "tostring", "hashcode" or "equal"

命名方法`tostring`，`hashcode`或者`equal`是：

- 拼写错误导致的错误。本意是覆盖`toString`, `Object.hashCode()`（请注意驼峰命名法）或 `Object.equals`（请注意末尾的“s”），但应用程序并未按预期运行。
- 这是故意的。但是这个名字会让其他开发人员感到困惑，他们可能注意不到命名差异，或者认为这是一个错误。

在两种情况下，都应重命名该方法。

不合规代码示例

```
public int hashcode() { /* ... */ }  // Noncompliant

public String tostring() { /* ... */ } // Noncompliant

public boolean equal(Object obj) { /* ... */ }  // Noncompliant
```

合规解决方案

```
@Override
public int hashCode() { /* ... */ }

@Override
public String toString() { /* ... */ }

@Override
public boolean equals(Object obj) { /* ... */ }
```

## 95.方法不应该调用具有不兼容“@Transactional”值的同类方法

当使用 Spring 代理时，调用同一个类（例如`this.aMethod()`）中具有不兼容`@Transactional` 要求的方法将导致运行时异常，因为 Spring 只“看到”调用者，并且没有为正确调用被调用者做出任何规定。

因此，某些调用不应该在同一个类内进行：

|           从           |                    到                    |
| :--------------------: | :--------------------------------------: |
|   非`@Transactional`   |         强制、嵌套、必需、新要求         |
|         强制的         |       嵌套、从不、不支持、需要新的       |
|          嵌套          |       嵌套、从不、不支持、需要新的       |
|          绝不          |         强制、嵌套、必需、新要求         |
|         不支持         |         强制、嵌套、必需、新要求         |
| 必需或`@Transactional` |       嵌套、从不、不支持、需要新的       |
|        需要新的        |       嵌套、从不、不支持、需要新的       |
|          支持          | 强制、嵌套、从不、不支持、必需、需要新的 |

不合规代码示例

```
@Override
public void doTheThing() {
  // ...
  actuallyDoTheThing();  // Noncompliant
}

@Override
@Transactional
public void actuallyDoTheThing() {
  // ...
}
```

## 96.组合使用的最小值和最大值不应总是返回相同的值

Min and max used in combination should not always return the same value

当使用`Math.min()`和`Math.max()`进行边界检查时，向每个方法输入正确的操作数非常重要。应与被检查范围的上限一起使用，而**应**`Math.min()`与范围的**下限**一起使用。反过来，结果将始终是范围的同一端。`Math.max()`

不合规代码示例

```
  private static final int UPPER = 20;
  private static final int LOWER = 0;

  public int doRangeCheck(int num) {    // Let's say num = 12
    int result = Math.min(LOWER, num);  // result = 0
    return Math.max(UPPER, result);     // Noncompliant; result is now 20: even though 12 was in the range
  }
```

合规解决方案

交换方法`min()`和`max()`调用而不改变参数。

```
  private static final int UPPER = 20;
  private static final int LOWER = 0;

  public int doRangeCheck(int num) {    // Let's say num = 12
    int result = Math.max(LOWER, num);  // result = 12
    return Math.min(UPPER, result);     // Compliant; result is still 12
  }
```

或交换边界`UPPER`并`LOWER`用作参数而不改变调用的方法。

```
  private static final int UPPER = 20;
  private static final int LOWER = 0;

  public int doRangeCheck(int num) {    // Let's say num = 12
    int result = Math.min(UPPER, num);  // result = 12
    return Math.max(LOWER, result);     // Compliant; result is still 12
  }
```

## 97.对于可能为“MIN_VALUE”的数字，不应使用“Math.abs”或否定

Neither "Math.abs" nor negation should be used on numbers that could be "MIN_VALUE"

调用 可能会`hashCode`返回`Integer.MIN_VALUE`。取此类哈希码的绝对值，您仍会得到一个负数。由于您的代码可能会假设它是一个正值，因此您的结果将不可靠。

类似地，可以从或任何对象的方法 `Integer.MIN_VALUE`返回， 也可以从 返回。 调用这些方法返回的值同样是不明智的。`Random.nextInt()``compareTo``Long.MIN_VALUE``Random.nextLong()``Math.abs`

不合规代码示例

```
public void doSomething(String str) {
  if (Math.abs(str.hashCode()) > 0) { // Noncompliant
    // ...
  }
}
```

合规解决方案

```
public void doSomething(String str) {
  if (str.hashCode() != 0) {
    // ...
  }
}
```

## 98.Non-primitive fields should not be "volatile"

标记数组`volatile`意味着数组本身将始终被读取且永远不会被线程缓存，但数组*中的*项不会。同样，标记可变对象字段`volatile`意味着对象*引用*是，`volatile`但对象本身不是，并且其他线程可能看不到对象状态的更新。

可以使用相关 AtomicArray 类（例如）通过数组来解决这个问题`AtomicIntegerArray`。对于可变对象，`volatile`应删除，并使用其他方法来确保线程安全，例如同步或 ThreadLocal 存储。

不合规代码示例

```
private volatile int [] vInts;  // Noncompliant
private volatile MyObj myObj;  // Noncompliant
```

合规解决方案

```
private AtomicIntegerArray vInts;
private MyObj myObj;
```

## 99.非公共方法不应该是“@Transactional”

Non-public methods should not be "@Transactional"

标记非公共方法`@Transactional`既无用又容易引起误解，因为 Spring 无法“看到”非`public` 方法，因此无法为它们的正确调用提供任何保障。Spring 也无法为它所调用的方法所调用的方法提供任何保障。

`private`因此，例如，标记一个方法`@Transactional`只能导致运行时错误或异常（如果该方法实际上被写成）`@Transactional`。

不合规代码示例

```
@Transactional  // Noncompliant
private void doTheThing(ArgClass arg) {
  // ...
}
```

## 100.不应编写不可序列化的类

Non-serializable classes should not be written

不可序列化类中的任何内容都不会写入文件，尝试序列化此类类将导致抛出异常。只有此类类`implements Serializable`或扩展此类类的类才能成功序列化（或反序列化）。

不合规代码示例

```
public class Vegetable {  // neither implements Serializable nor extends a class that does
  //...
}

public class Menu {
  public void meal() throws IOException {
    Vegetable veg;
    //...
    FileOutputStream fout = new FileOutputStream(veg.getName());
    ObjectOutputStream oos = new ObjectOutputStream(fout);
    oos.writeObject(veg);  // Noncompliant. Nothing will be written
  }
}
```

合规解决方案

```
public class Vegetable implements Serializable {  // can now be serialized
  //...
}

public class Menu {
  public void meal() throws IOException {
    Vegetable veg;
    //...
    FileOutputStream fout = new FileOutputStream(veg.getName());
    ObjectOutputStream oos = new ObjectOutputStream(fout);
    oos.writeObject(veg);
  }
}
```

## 101.不可序列化的对象不应该存储在“HttpSession”对象中

Non-serializable objects should not be stored in "HttpSession" objects

如果您不打算将`HttpSession`对象写入文件，那么`serializable`在其中存储非对象似乎不是什么大问题。但无论您是否明确序列化会话，它都可能被写入磁盘，因为服务器在称为“钝化”的过程中管理其内存使用。此外，一些服务器会在关闭时自动将其活动会话写入文件并在启动时反序列化任何此类会话。

重点是，即使`HttpSession`没有`extend Serializable`，您仍然必须假设它将被序列化，并且了解如果您在会话中存储了不可序列化的对象，则会导致错误。

不合规代码示例

```
public class Address {
  //...
}

//...
HttpSession session = request.getSession();
session.setAttribute("address", new Address());  // Noncompliant; Address isn't serializable
```

## 102.非线程安全字段不应该是静态的

Non-thread-safe fields should not be static

标准 Java 库中的类并非全部都是线程安全的。以多线程方式使用它们很可能会在运行时导致数据问题或异常。

`Calendar`当、`DateFormat`、`javax.xml.xpath.XPath`或 的 实例`javax.xml.validation.SchemaFactory`被标记为时，此规则会引起问题`static`。

不合规代码示例

```
public class MyClass {
  private static SimpleDateFormat format = new SimpleDateFormat("HH-mm-ss");  // Noncompliant
  private static Calendar calendar = Calendar.getInstance();  // Noncompliant
```

合规解决方案

```
public class MyClass {
  private SimpleDateFormat format = new SimpleDateFormat("HH-mm-ss");
  private Calendar calendar = Calendar.getInstance();
```

## 103.不应取消引用空指针

Null pointers should not be dereferenced

`null`永远不要取消引用/访问对 的引用。这样做会`NullPointerException`导致抛出 。在最好的情况下，这样的异常会导致程序突然终止。在最坏的情况下，它可能会暴露对攻击者有用的调试信息，或者可能允许攻击者绕过安全措施。

请注意，当它们存在时，此规则将利用[JSR-305](https://jcp.org/en/jsr/detail?id=305)中定义的注释`@CheckForNull`来了解哪些值是可空的，哪些值不是可空的，除非在参数上使用，根据约定，它应该始终与 null 一起使用。`@Nonnull``@Nonnull``equals`

不合规代码示例

```
@CheckForNull
String getName(){...}

public boolean isNameEmpty() {
  return getName().length() == 0; // Noncompliant; the result of getName() could be null, but isn't null-checked
}
Connection conn = null;
Statement stmt = null;
try{
  conn = DriverManager.getConnection(DB_URL,USER,PASS);
  stmt = conn.createStatement();
  // ...

}catch(Exception e){
  e.printStackTrace();
}finally{
  stmt.close();   // Noncompliant; stmt could be null if an exception was thrown in the try{} block
  conn.close();  // Noncompliant; conn could be null if an exception was thrown
}
private void merge(@Nonnull Color firstColor, @Nonnull Color secondColor){...}

public  void append(@CheckForNull Color color) {
    merge(currentColor, color);  // Noncompliant; color should be null-checked because merge(...) doesn't accept nullable parameters
}
void paint(Color color) {
  if(color == null) {
    System.out.println("Unable to apply color " + color.toString());  // Noncompliant; NullPointerException will be thrown
    return;
  }
  ...
}
```

## 104.测试已检查异常时仅需调用一次方法

Only one method invocation is expected when testing checked 例外

当验证代码是否引发异常时，一个好的做法是避免在测试代码中进行多个方法调用，以明确测试的内容。

当两种方法可以引发相同的**检查**异常时，不遵守这种良好做法是一个错误，因为不可能知道真正测试了什么。

您应该确保在测试代码中只有一种方法能够引发预期的检查异常。

不合规代码示例

```
@Test
public void testG() {
  // Do you expect g() or f() throwing the exception?
  assertThrows(IOException.class, () -> g(f(1)) ); // Noncompliant
}

@Test
public void testGTryCatchIdiom() {
  try { // Noncompliant
    g(f(1));
    Assert.fail("Expected an IOException to be thrown");
  } catch (IOException e) {
    // Test exception message...
  }
}

int f(int x) throws IOException {
  // ...
}

int g(int x) throws IOException {
  // ...
}
```

合规解决方案

```
@Test
public void testG() {
  int y = f(1);
  // It is explicit that we expect an exception from g() and not f()
  assertThrows(IOException.class, () -> g(y) );
}

@Test
public void testGTryCatchIdiom() {
  int y = f(1);
  try {
    g(y);
    Assert.fail("Expected an IOException to be thrown");
  } catch (IOException e) {
    // Test exception message...
  }
}
```

## 105.可选值只能在调用 isPresent() 后访问

Optional value should only be accessed after calling isPresent()

`ptional``Optional`value 可以保存值，也可以不保存值。可以使用方法访问 保存的值`get()`，但它会抛出一个

```
NoSuchElementException`如果没有值存在。为了避免异常，应始终在调用 之前调用`isPresent()`或方法。`! isEmpty()``get()
```

或者，请注意，可以使用其他方法（例如`orElse(...)`，`orElseGet(...)`或）`orElseThrow(...)`来指定如何处理空的`Optional`。

不合规代码示例

```
Optional<String> value = this.getOptionalValue();

// ...

String stringValue = value.get(); // Noncompliant
if (methodThatReturnsOptional().isEmpty()) {
  throw new NotFoundException();
}
String value = methodThatReturnsOptional().get(); // Noncompliant: indirect access, we consider that two consecutive calls can return different values.
```

合规解决方案

```
this.getOptionalValue().ifPresent(stringValue ->
  // Do something with stringValue
);
```

or

```
Optional<String> value = this.getOptionalValue();

// ...

if (value.isPresent()) {
  String stringValue = value.get();
}
```

or

```
Optional<String> value = this.getOptionalValue();

// ...

String stringValue = value.orElse("default");
Optional<String> optional = methodThatReturnsOptional();
if (optional.isEmpty()) {
  throw new NotFoundException();
}
String value = optional.get();
```

## 106.覆盖应该与其父类方法同步

Overrides should match their parent class methods in synchronization

当方法本身不是时`@Overrides`，结果可能是不正确的同步，因为调用者依赖于父类承诺的线程安全。`synchronized``synchronized`

不合规代码示例

```
public class Parent {

  synchronized void foo() {
    //...
  }
}

public class Child extends Parent {

 @Override
  public void foo () {  // Noncompliant
    // ...
    super.foo();
  }
}
```

合规解决方案

```
public class Parent {

  synchronized void foo() {
    //...
  }
}

public class Child extends Parent {

  @Override
  synchronized void foo () {
    // ...
    super.foo();
  }
}
```

## 107.Printf 样式的格式字符串不应导致运行时出现意外行为

Printf-style format strings should not lead to unexpected behavior at runtime

由于`printf`-style 格式字符串是在运行时解释的，而不是由 Java 编译器验证的，因此它们可能包含导致意外行为或运行时错误的错误。此规则在调用、、、 和类的方法以及 或类的方法时静态验证`printf`-style 格式的良好行为。`format(...)``java.util.Formatter``java.lang.String``java.io.PrintStream``MessageFormat``java.io.PrintWriter``printf(...)``java.io.PrintStream``java.io.PrintWriter`

不合规代码示例

```
String.format("The value of my integer is %d", "Hello World");  // Noncompliant; an 'int' is expected rather than a String
String.format("Duke's Birthday year is %tX", c);  //Noncompliant; X is not a supported time conversion character
String.format("Display %0$d and then %d", 1);   //Noncompliant; arguments are numbered starting from 1
String.format("Not enough arguments %d and %d", 1);  //Noncompliant; the second argument is missing
String.format("%< is equals to %d", 2);   //Noncompliant; the argument index '<' refers to the previous format specifier but there isn't one

MessageFormat.format("Result {1}.", value); // Noncompliant; Not enough arguments. (first element is {0})
MessageFormat.format("Result {{0}.", value); // Noncompliant; Unbalanced number of curly brace (single curly braces should be escaped)
MessageFormat.format("Result ' {0}", value); // Noncompliant; Unbalanced number of quotes (single quote must be escaped)

java.util.logging.Logger logger;
logger.log(java.util.logging.Level.SEVERE, "Result {1}!", 14); // Noncompliant - Not enough arguments.

org.slf4j.Logger slf4jLog;
org.slf4j.Marker marker;

slf4jLog.debug(marker, "message {}"); // Noncompliant - Not enough arguments.

org.apache.logging.log4j.Logger log4jLog;
log4jLog.debug("message {}"); // Noncompliant - Not enough arguments.
```

合规解决方案

```
String.format("The value of my integer is %d", 3);
String.format("Duke's Birthday year is %tY", c);
String.format("Display %1$d and then %d", 1);
String.format("Not enough arguments %d and %d", 1, 2);
String.format("%d is equals to %<", 2);

MessageFormat.format("Result {0}.", value);
MessageFormat.format("Result {0} & {1}.", value, value);
MessageFormat.format("Result {0}.", myObject);

java.util.logging.Logger logger;
logger.log(java.util.logging.Level.SEVERE, "Result {1},{2}!", 14, 2);

org.slf4j.Logger slf4jLog;
org.slf4j.Marker marker;

slf4jLog.debug(marker, "message {}", 1);

org.apache.logging.log4j.Logger log4jLog;
log4jLog.debug("message {}", 1);
```

## 108.原始字节值不应与移位结合用于按位运算

Raw byte values should not be used in bitwise operations in combination with shifts

当读取字节以构建其他原始值（例如`int`s 或`long`s）时，这些`byte`值会自动提升，但该提升可能会产生意外结果。

例如，整数 640 的二进制表示形式为`0b0000_0010_1000_0000`，也可以用 (无符号) 字节数组 来表示`[2, 128]`。但是，由于 Java 使用二进制补码，因此整数在有符号字节中的表示形式为`[2, -128]`（因为`byte` `0b1000_0000`被提升为`int` `0b1111_1111_1111_1111_1111_1111_1000_0000`）。因此，尝试通过移位和添加字节值而不考虑符号来重建初始整数将不会产生预期的结果。

为了防止这种意外的值转换，请使用按位与（`&`）将`byte`值与`0xff` （255）相结合，然后关闭所有高位。

`byte`当将值用作不带 的操作数`& 0xff`且与移位相结合时，此规则会引发问题。

不合规代码示例

```
  int intFromBuffer() {
    int result = 0;
    for (int i = 0; i < 4; i++) {
      result = (result << 8) | readByte(); // Noncompliant
    }
    return result;
  }
```

合规解决方案

```
  int intFromBuffer() {
    int result = 0;
    for (int i = 0; i < 4; i++) {
      result = (result << 8) | (readByte() & 0xff);
    }
    return result;
  }
```

## 109.不应使用Reflection来检查非运行时注释

Reflection should not be used to check non-runtime annotations

注释的作者可以为其设置以下三种保留策略之一：

- `RetentionPolicy.SOURCE`- 这些注释在编译期间被删除，例如`@Override`， `@SuppressWarnings`。
- `RetentionPolicy.CLASS`- 这些注释存在于已编译的类中，但不会在运行时加载到 JVM 中。这是默认设置。
- `RetentionPolicy.RUNTIME`- 这些注释存在于类文件中并加载到JVM中。

只有被赋予了`RUNTIME`保留策略的注解才可用于反射。使用任何其他保留策略测试注解都只是一种错误，因为测试总是会返回 false。

此规则检查是否使用反射来检测没有`RUNTIME`保留的注释。

不合规代码示例

```
Method m = String.class.getMethod("getBytes", new Class[] {int.class,
int.class, byte[].class, int.class});
if (m.isAnnotationPresent(Override.class)) {  // Noncompliant; test will always return false, even when @Override is present in the code
```

## 110.不应使用Reflection 来增加记录字段的可访问性

Reflection should not be used to increase accessibility of records' fields

一般来说，改变或绕过类、方法或字段的可访问性会违反封装原则，并可能导致运行时错误。对于记录，情况甚至更加棘手：您无法更改记录字段的可见性，并且尝试更新现有值将导致`IllegalAccessException`运行时错误。

当使用反射来改变记录字段的可见性时，以及当使用它来直接更新记录的字段值时，此规则会引发问题。

不合规代码示例

```
record Person(String name, int age) {}

Person person = new Person("A", 26);
Field field = Person.class.getDeclaredField("name");
field.setAccessible(true); // secondary
field.set(person, "B"); // Noncompliant
```

## 111.正则表达式替代方案不应该是多余的

Regex alternatives should not be redundant

如果正则表达式中的替代项仅匹配已被另一个替代项匹配的内容，则该替代项是多余的并且没有任何用处。

在最好的情况下，这意味着有问题的子模式只是多余的，应该被删除。在最坏的情况下，这表明这个正则表达式与它想要匹配的内容不匹配，应该重新编写。

不合规代码示例

```
"[ab]|a"   // The "|a" is redundant because "[ab]" already matches "a"
".*|a"     // .* matches everything, so any other alternative is redundant
```

合规解决方案

```
"[ab]"
".*"
```

## 112.正则表达式边界不应该以永远无法匹配的方式使用

Regex boundaries should not be used in a way that can never be matched

在正则表达式中，边界`^`和`\A`只能匹配输入的开头（或者，在 `^`与标志结合的情况下`MULTILINE`，匹配行的开头）和`$`，`\Z`并且`\z` 只能匹配结尾。

这些模式可能会被误用，例如意外切换`^`并`$`创建永远无法匹配的模式。

不合规代码示例

```
// This can never match because $ and ^ have been switched around
Pattern.compile("$[a-z]+^"); // Noncompliant
```

合规解决方案

```
Pattern.compile("^[a-z]+$");
```

## 113.正则表达式lookahead assertions不应该相互矛盾

### Regex lookahead assertions should not be contradictory

lookahead assertions是一种正则表达式功能，可以提前查看输入而不消耗输入。它通常用在正则表达式的末尾，以确保子字符串仅在其后跟特定模式时才匹配。

但是，它们也可以用在正则表达式的中间（或开头）。在这种情况下，前瞻之后的内容可能与前瞻内的模式不匹配。这使得前瞻无法匹配，这表明正则表达式中存在错误，需要修复。

不合规代码示例

```
Pattern.compile("(?=a)b"); // Noncompliant, the same character can't be equal to 'a' and 'b' at the same time
```

合规解决方案

```
Pattern.compile("(?<=a)b");
Pattern.compile("a(?=b)");
```

## 114.所有格量词后面的正则表达式模式不应该总是失败

Regex patterns following a possessive quantifier should not always fail

如下所示的正则表达式模式中所有格量词通过消除不必要的回溯来提高性能：

```
?+、*+、++、{n}+、{n,}+、{n,m}+
```

但是，由于所有格量词不会保持回溯位置，也不会返回，因此后续子模式不应仅匹配相似的字符。否则，所有格量词会消耗掉所有可能匹配后续子模式的字符，而后续子模式将不剩下任何内容。

不合规代码示例

```
Pattern pattern1 = Pattern.compile("a++abc");       // Noncompliant, the second 'a' never matches
Pattern pattern2 = Pattern.compile("\\d*+[02468]"); // Noncompliant, the sub-pattern "[02468]" never matches
```

合规解决方案

```
Pattern pattern1 = Pattern.compile("aa++bc");            // Compliant, for example it can match "aaaabc"
Pattern pattern2 = Pattern.compile("\\d*+(?<=[02468])"); // Compliant, for example it can match an even number like "1234"
```

## 115.正则表达式应该在语法上有效

Regular expressions should be syntactically valid

正则表达式有自己的语法，正则表达式引擎可以理解。如果正则表达式不符合该语法，则引擎将在运行时抛出异常。

为了避免语法错误，当需要逐字匹配特殊字符时，应使用反斜杠进行转义，并且对捕获组的引用应使用正确拼写的组名或编号。

要匹配文字字符串而不是正则表达式，要么转义所有特殊字符，`Pattern.LITERAL`要么使用不使用正则表达式的标志或方法。

不合规代码示例

```
Pattern.compile("([");
str.matches("([");
str.replaceAll("([", "{");
str.matches("(\\w+-(\\d+)");
```

合规解决方案

```
Pattern.compile("\\(\\[");
Pattern.compile("([", Pattern.LITERAL);
str.equals("([");
str.replace("([", "{");
str.matches("(\\w+)-(\\d+)");
```

## 116.正则表达式不应该溢出堆栈

Regular expressions should not overflow the stack

Java 正则表达式引擎使用递归方法调用来实现回溯。因此，当正则表达式中的重复包含多个路径（即重复的主体包含替代 ( )、可选元素或另一个重复）时，尝试匹配正则表达式可能会导致大量输入导致堆栈溢出。当使用所有格量词（例如， 而不是）或在重复中使用字符类（例如，而不是）时`|`，不会发生这种情况。`*+``*``[ab]*``(a|b)*`

溢出堆栈所需的输入大小取决于各种因素，当然包括 JVM 的堆栈大小。如果每次重复迭代都要经过多个常量字符的链，则可以显著增加可处理的输入大小，因为正则表达式引擎将匹配这些连续的字符而无需调用任何递归。

例如，在堆栈大小为 1MB 的 JVM 上，正则表达式`(?:a|b)*`在匹配大约 6000 个字符后将溢出堆栈（实际数字可能因 JVM 版本而异，甚至在同一个 JVM 上多次运行也可能不同），而`(?:abc|def)*`可以处理大约 15000 个字符。

由于堆栈增长通常无法轻易避免，因此此规则仅报告正则表达式中的问题，如果它们会导致实际大小的输入出现堆栈溢出。您可以调整参数`maxStackConsumptionFactor`来调整这一点。

不合规代码示例

```
Pattern.compile("(a|b)*"); // Noncompliant
Pattern.compile("(.|\n)*"); // Noncompliant
Pattern.compile("(ab?)*"); // Noncompliant
```

合规解决方案

```
Pattern.compile("[ab]*"); // Character classes don't cause recursion the way that '|' does
Pattern.compile("(?s).*"); // Enabling the (?s) flag makes '.' match line breaks, so '|\n' isn't necessary
Pattern.compile("(ab?)*+"); // Possessive quantifiers don't cause recursion because they disable backtracking
```

## 117.相关的“if/else if”语句不应具有相同的条件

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
}
```

合规解决方案

```
if (param == 1)
  openWindow();
else if (param == 2)
  closeWindow();
else if (param == 3)
  moveWindowToTheBackground();
}
```

## 118.正则表达式中的重复模式不应匹配空字符串

Repeated patterns in regular expressions should not match the empty string

正则表达式不应包含其主体与空字符串匹配的重复模式。这通常表示正则表达式的某个部分是多余的，或者没有达到作者的预期。

不合规代码示例

```
"(?:)*"      // same as the empty regex, the '*' accomplishes nothing
"(?:|x)*"    // same as the empty regex, the alternative has no effect
"(?:x|)*"    // same as 'x*', the empty alternative has no effect
"(?:x*|y*)*" // same as 'x*', the first alternative would always match, y* is never tried
"(?:x?)*"    // same as 'x*'
"(?:x?)+"    // same as 'x*'
```

合规解决方案

```
"x*"
```

## 119.资源应该关闭

Resources should be closed

`Closeable`实现该接口或其父接口 的连接、流、文件和其他类`AutoCloseable`在使用后需要关闭。此外，该`close`调用必须在块中进行`finally`，否则异常可能会阻止调用。最好在类实现时`AutoCloseable`，应使用“try-with-resources”模式创建资源，并自动关闭。

如果无法正确关闭资源，将导致资源泄漏，这可能会首先导致应用程序崩溃，然后可能导致应用程序所在的盒子崩溃。

不合规代码示例

```
private void readTheFile() throws IOException {
  Path path = Paths.get(this.fileName);
  BufferedReader reader = Files.newBufferedReader(path, this.charset);
  // ...
  reader.close();  // Noncompliant
  // ...
  Files.lines("input.txt").forEach(System.out::println); // Noncompliant: The stream needs to be closed
}

private void doSomething() {
  OutputStream stream = null;
  try {
    for (String property : propertyList) {
      stream = new FileOutputStream("myfile.txt");  // Noncompliant
      // ...
    }
  } catch (Exception e) {
    // ...
  } finally {
    stream.close();  // Multiple streams were opened. Only the last is closed.
  }
}
```

合规解决方案

```
private void readTheFile(String fileName) throws IOException {
    Path path = Paths.get(fileName);
    try (BufferedReader reader = Files.newBufferedReader(path, StandardCharsets.UTF_8)) {
      reader.readLine();
      // ...
    }
    // ..
    try (Stream<String> input = Files.lines("input.txt"))  {
      input.forEach(System.out::println);
    }
}

private void doSomething() {
  OutputStream stream = null;
  try {
    stream = new FileOutputStream("myfile.txt");
    for (String property : propertyList) {
      // ...
    }
  } catch (Exception e) {
    // ...
  } finally {
    stream.close();
  }
}
```

例外

以下类的实例被该规则忽略，因为`close`它们没有效果：

- `java.io.ByteArrayOutputStream`
- `java.io.ByteArrayInputStream`
- `java.io.CharArrayReader`
- `java.io.CharArrayWriter`
- `java.io.StringReader`
- `java.io.StringWriter`

Java 7 引入了 try-with-resources 语句，该语句隐式关闭`Closeables`。此规则将忽略在 try-with-resources 语句中打开的所有资源。

```
try (BufferedReader br = new BufferedReader(new FileReader(fileName))) {
  //...
}
catch ( ... ) {
  //...
}
```

## 120.没有副作用的函数的返回值不应该被忽略

Return values from functions without side effects should not be ignored

当对函数的调用没有任何副作用时，如果结果被忽略，那么调用还有什么意义呢？在这种情况下，要么函数调用是无用的，应该被删除，要么源代码不会按预期运行。

为了防止产生任何误报，此规则仅在 Java API 中以下预定义的不可变类列表上触发问题：

- `java.lang.String`
- `java.lang.Boolean`
- `java.lang.Integer`
- `java.lang.Double`
- `java.lang.Float`
- `java.lang.Byte`
- `java.lang.Character`
- `java.lang.Short`
- `java.lang.StackTraceElement`
- `java.time.DayOfWeek`
- `java.time.Duration`
- `java.time.Instant`
- `java.time.LocalDate`
- `java.time.LocalDateTime`
- `java.time.LocalTime`
- `java.time.Month`
- `java.time.MonthDay`
- `java.time.OffsetDateTime`
- `java.time.OffsetTime`
- `java.time.Period`
- `java.time.Year`
- `java.time.YearMonth`
- `java.time.ZonedDateTime`
- `java.math.BigInteger`
- `java.math.BigDecimal`
- `java.util.Optional`

以及以下类的方法：

- ```
  java.util.Collection
  ```

  ：

  - `size()`
  - `isEmpty()`
  - `contains(...)`
  - `containsAll(...)`
  - `iterator()`
  - `toArray()`

- ```
  java.util.Map
  ```

  ：

  - `size()`
  - `isEmpty()`
  - `containsKey(...)`
  - `containsValue(...)`
  - `get(...)`
  - `getOrDefault(...)`
  - `keySet()`
  - `entrySet()`
  - `values()`

- ```
  java.util.stream.Stream
  ```

  - `toArray`
  - `reduce`
  - `collect`
  - `min`
  - `max`
  - `count`
  - `anyMatch`
  - `allMatch`
  - `noneMatch`
  - `findFirst`
  - `findAny`
  - `toList`

  

不合规代码示例

```
public void handle(String command){
  command.toLowerCase(); // Noncompliant; result of method thrown away
  ...
}
```

合规解决方案

```
public void handle(String command){
  String formattedCommand = command.toLowerCase();
  ...
}
```

- 例外

  当以下两个条件均满足时，此规则不会引起问题：

  - 方法调用位于`try`带有关联`catch`子句的块中。
  - 方法名称以“parse”、“format”、“decode”或“valueOf”开头，或者方法是`String.getBytes(Charset)`。

```
private boolean textIsInteger(String textToCheck) {

    try {
        Integer.parseInt(textToCheck, 10); // OK
        return true;
    } catch (NumberFormatException ignored) {
        return false;
    }
}
```

## 121.当返回值包含操作状态代码时，不应忽略

Return values should not be ignored when they contain the operation status code

当函数调用的返回值包含操作状态代码时，应该测试该值以确保操作成功完成。

当忽略以下返回值时，此规则会引起问题：

- `java.io.File`返回状态代码的操作（ 除外`mkdirs`）
- `Iterator.hasNext()`
- `Enumeration.hasMoreElements()`
- `Lock.tryLock()`
- 非 void`Condition.await*`方法
- `CountDownLatch.await(long, TimeUnit)`
- `Semaphore.tryAcquire`
- `BlockingQueue`：`offer`，`remove`

不合规代码示例

```
public void doSomething(File file, Lock lock) {
  file.delete();  // Noncompliant
  // ...
  lock.tryLock(); // Noncompliant
}
```

合规解决方案

```
public void doSomething(File file, Lock lock) {
  if (!lock.tryLock()) {
    // lock failed; take appropriate action
  }
  if (!file.delete()) {
    // file delete failed; take appropriate action
  }
}
```

## 122.Servlet 不应具有可变的实例字段

Servlets should not have mutable instance fields

根据约定，servlet 容器会为每个 servlet 创建一个实例，然后为每个新传入的 HTTP 请求附加一个专用线程来处理该请求。因此，所有线程都共享 servlet 实例，并进而共享它们的实例字段。为了防止运行时出现任何误解和意外行为，所有 servlet 字段都应为`static`and/or `final`，或者干脆删除。

在 Struts 1.X 中，也存在同样的约束`org.apache.struts.action.Action`。

不合规代码示例

```
public class MyServlet extends HttpServlet {
  private String userName;  //As this field is shared by all users, it's obvious that this piece of information should be managed differently
  ...
}
```

or

```
public class MyAction extends Action {
  private String userName;  //Same reason
  ...
}
```

- 例外
  - `@javax.inject.Inject`带有、`@javax.ejb.EJB`、 `@org.springframework.beans.factory.annotation.Autowired`、注释的字段`@javax.annotation.Resource`
  - `init()`在或`init(ServletConfig config)`方法中初始化的字段

## 123.不应进行愚蠢的平等检查

Silly equality checks should not be made

不同类型的比较总是会返回 false。可以简单地删除比较及其所有依赖代码。这包括：

- 将对象与 null 进行比较
- 将对象与不相关的原始对象进行比较（例如，将字符串与 int 进行比较）
- 比较不相关的类别
- 比较不相关的`class`和`interface`
- 比较不相关的`interface`类型
- 将数组与非数组进行比较
- 比较两个数组

具体来说，对于数组来说，由于数组不会覆盖`Object.equals()`，因此调用`equals`两个数组与比较它们的地址相同。这意味着`array1.equals(array2)`等同于`array1==array2`。

然而，一些开发人员可能希望`Array.equals(Object obj)`做比简单的内存地址比较更多的事情，例如比较两个数组的大小和内容。相反，`==`运算符或`Arrays.equals(array1, array2)`应该始终与数组一起使用。

不合规代码示例

```
interface KitchenTool { ... };
interface Plant {...}

public class Spatula implements KitchenTool { ... }
public class Tree implements Plant { ...}
//...

Spatula spatula = new Spatula();
KitchenTool tool = spatula;
KitchenTool [] tools = {tool};

Tree tree = new Tree();
Plant plant = tree;
Tree [] trees = {tree};


if (spatula.equals(tree)) { // Noncompliant; unrelated classes
  // ...
}
else if (spatula.equals(plant)) { // Noncompliant; unrelated class and interface
  // ...
}
else if (tool.equals(plant)) { // Noncompliant; unrelated interfaces
  // ...
}
else if (tool.equals(tools)) { // Noncompliant; array & non-array
  // ...
}
else if (trees.equals(tools)) { // Noncompliant; incompatible arrays
  // ...
}
else if (tree.equals(null)) { // Noncompliant
  // ...
}
```

## 124.不应进行愚蠢的字符串操作

Silly String operations should not be made

从 0 到末尾创建子字符串是愚蠢的。最终得到的字符串与开始时的字符串相同。使用 的值`String.length` 作为子字符串的开头或结尾也会产生类似的可预测结果。

`String.contains`使用与调用包含的字符串相同的参数进行调用是没有意义的。

不合规代码示例

```
String speech = "Now is the time for all good people to come to the aid of their country.";

String s1 = speech.substring(0); // Noncompliant. Yields the whole string
String s2 = speech.substring(speech.length()); // Noncompliant. Yields "";
String s3 = speech.substring(5,speech.length()); // Noncompliant. Use the 1-arg version instead

if (speech.contains(speech)) { // Noncompliant
 // always true
}
```

合规解决方案

```
String speech = "Now is the time for all good people to come to the aid of their country.";

String s1 = speech;
String s2 = "";
String s3 = speech.substring(5);
```

## 125.字符串和Boxed types应使用“equals()”进行比较

Strings and Boxed types should be compared using "equals()"

`java.lang.String`比较两个或装箱类型的实例（例如`java.lang.Integer`使用引用相等`==`或）几乎总是错误的`!=`，因为它不是比较实际值而是比较内存中的位置。

不合规代码示例

```
String firstName = getFirstName(); // String overrides equals
String lastName = getLastName();

if (firstName == lastName) { ... }; // Non-compliant; false even if the strings have the same value
```

合规解决方案

```
String firstName = getFirstName();
String lastName = getLastName();

if (firstName != null && firstName.equals(lastName)) { ... };
```

## 126.不应在基于值的类的实例上进行同步

Synchronization should not be done on instances of value-based classes

已池化并可能被重用的对象不应用于同步。如果这样做，可能会导致不相关的线程死锁，并产生无用的堆栈跟踪。具体来说，`String`文字和装箱的基元（如整数）不应用作锁定对象，因为它们已池化并被重用。对象的情况更糟`Boolean`，因为可能只有两个实例 `Boolean`，`Boolean.TRUE`并且`Boolean.FALSE`每个使用布尔值的类都将引用这两个实例之一。

以下是不应用于同步的类型列表：

- java.lang 中的原始包装类；
- java.lang.Runtime.Version 类；
- java.util 中的“可选”类：Optional、OptionalInt、OptionalLong 和 OptionalDouble；
- java.time API 中的许多类：Instant、LocalDate、LocalTime、LocalDateTime、ZonedDateTime、ZoneId、OffsetTime、OffsetDateTime、ZoneOffset、Duration、Period、Year、YearMonth 和 MonthDay，以及 java.time.chrono 中的：MinguoDate、HijrahDate、JapaneseDate 和 ThaiBuddhistDate；
- 接口java.lang.ProcessHandle及其实现类；
- java.util中集合工厂的实现类：List.of、List.copyOf、Set.of、Set.copyOf、Map.of、Map.copyOf、Map.ofEntries、Map.entry。

不合规代码示例

```
private static final Boolean bLock = Boolean.FALSE;
private static final Integer iLock = Integer.valueOf(0);
private static final String sLock = "LOCK";
private static final List<String> listLock = List.of("a", "b", "c", "d");

public void doSomething() {

  synchronized(bLock) {  // Noncompliant
    // ...
  }
  synchronized(iLock) {  // Noncompliant
    // ...
  }
  synchronized(sLock) {  // Noncompliant
    // ...
  }
  synchronized(listLock) {  // Noncompliant
    // ...
  }
```

合规解决方案

```
private static final Object lock1 = new Object();
private static final Object lock2 = new Object();
private static final Object lock3 = new Object();
private static final Object lock4 = new Object();

public void doSomething() {

  synchronized(lock1) {
    // ...
  }
  synchronized(lock2) {
    // ...
  }
  synchronized(lock3) {
    // ...
  }
  synchronized(lock4) {
    // ...
  }
```

## 127.测试方法不应该使用竞争注释进行注释

Tests method should not be annotated with competing annotations

使用多个测试相关的注释来注释单元测试不仅无用，而且还可能导致意外行为，例如测试失败或不必要的副作用。

当测试方法使用以下多个竞争注释进行注释时，此规则会报告问题：

- @测试
- @RepeatedTest
- @ParameterizedTest
- @TestFactory
- @TestTemplate

不合规代码示例

```
@Test
@RepeatedTest(2) // Noncompliant, this test will be repeated 3 times
void test() { }

@ParameterizedTest
@Test
@MethodSource("methodSource")
void test2(int argument) { } // Noncompliant, this test will fail with ParameterResolutionException
```

合规解决方案

```
@RepeatedTest(2)
void test() { }

@ParameterizedTest
@MethodSource("methodSource")
void test2(int argument) { }
```

## 128.“可序列化”类的非可序列化超类应该具有无参数构造函数

The non-serializable super class of a "Serializable" class should have a no-argument constructor

当`Serializable`对象在其继承链中具有不可序列化的祖先时，对象反序列化（从文件重新实例化对象）从第一个不可序列化的类开始，并沿着链向下进行，添加每个后续子类的属性，直到最终对象被实例化。

为了创建不可序列化的祖先，需要调用其无参数构造函数。因此， `Serializable`类的不可序列化的祖先必须具有无参数构造函数。否则该类`Serializable`不可反序列化。

不合规代码示例

```
public class Fruit {
  private Season ripe;

  public Fruit (Season ripe) {...}
  public void setRipe(Season ripe) {...}
  public Season getRipe() {...}
}

public class Raspberry extends Fruit
        implements Serializable {  // Noncompliant; nonserializable ancestor doesn't have no-arg constructor
  private static final long serialVersionUID = 1;

  private String variety;

  public Raspberry(Season ripe, String variety) { ...}
  public void setVariety(String variety) {...}
  public String getVarity() {...}
}
```

合规解决方案

```
public class Fruit {
  private Season ripe;

  public Fruit () {...};  // Compliant; no-arg constructor added to ancestor
  public Fruit (Season ripe) {...}
  public void setRipe(Season ripe) {...}
  public Season getRipe() {...}
}

public class Raspberry extends Fruit
        implements Serializable {
  private static final long serialVersionUID = 1;

  private String variety;

  public Raspberry(Season ripe, String variety) {...}
  public void setVariety(String variety) {...}
  public String getVarity() {...}
}
```

## 129.不应调用 Object.finalize() 方法

The Object.finalize() method should not be called

根据官方 javadoc 文档，当垃圾收集器确定不再有对某个对象的引用时，垃圾收集器会对对象调用此 Object.finalize()。调用此方法明确违反了此约定，因此具有误导性。

不合规代码示例

```
public void dispose() throws Throwable {
  this.finalize();                       // Noncompliant
}
```

## 130.正则表达式转义序列 \cX 只能与 @-_ 范围内的字符一起使用

The regex escape sequence \cX should only be used with characters in the @-_ range

在正则表达式中，转义序列`\cX`，其中 X 代表任何字符，即`@`，任何大写 ASCII 字母、`[`、`\`、`]`或`^`，`_`表示“对应”于 后面字符的控制字符`\c`，即在 ASCII 编码中位于给定字符之前 64 个字节的控制字符。

在其他一些正则表达式引擎中（例如在 Perl 引擎中），此转义序列不区分大小写，并产生与`\cd`相同的控制字符`\cD`。进一步使用，任何 ASCII 字母，， ，，或 的字符将在这些引擎中产生警告或错误。在 Java 中，这两种情况都不成立，因为 Java 中字符的值总是与 64 进行异或，而不检查此操作是否有意义。由于这不会为超出范围的字符产生合理的结果，因此使用这样的字符几乎肯定是一个错误。`\c``@``[``\``]``^``_``@``_``\c`

不合规代码示例

```
Pattern.compile("\\ca"); // Noncompliant, 'a' is not an upper case letter
Pattern.compile("\\c!"); // Noncompliant, '!' is outside of the '@'-'_' range
```

合规解决方案

```
Pattern.compile("\\cA"); // Compliant, this will match the "start of heading" control character
Pattern.compile("\\c^"); // Compliant, this will match the "record separator" control character
```

## 131.“finalize()” 的签名应与“Object.finalize()” 的签名相匹配

The signature of "finalize()" should match that of "Object.finalize()"

`Object.finalize()`在对象不再被引用后的某个时刻被垃圾收集器调用。

一般来说，超载`Object.finalize()`不是一个好主意，因为：

- 垃圾收集器可能不会调用该过载。
- 用户不需要拨打电话`Object.finalize()`，否则会感到困惑。

但除此之外，如果方法没有真正覆盖的话，将方法命名为“finalize”是一个糟糕的主意`Object.finalize()`。

不合规代码示例

```
public int finalize(int someParameter) {        // Noncompliant
  /* ... */
}
```

合规解决方案

```
public int someBetterName(int someParameter) {  // Compliant
  /* ... */
}
```

## 132.应该检查从流读取返回的值

The value returned from a stream read should be checked

您不能假设任何给定的流读取调用都会填充`byte[]`传入方法的内容。相反，您必须检查 read 方法返回的值以查看读取了多少字节。如果不这样做，您就会引入既有害又难以重现的错误。

类似地，您不能假设`InputStream.skip`实际上会跳过请求的字节数，而必须检查从方法返回的值。

`InputStream.read`当调用接受 的方法`byte[]`但未检查返回值时，以及当 的返回值`InputStream.skip`未检查时，此规则会引起问题。此规则也适用于`InputStream`子类。

不合规代码示例

```
public void doSomething(String fileName) {
  try {
    InputStream is = new InputStream(file);
    byte [] buffer = new byte[1000];
    is.read(buffer);  // Noncompliant
    // ...
  } catch (IOException e) { ... }
}
```

合规解决方案

```
public void doSomething(String fileName) {
  try {
    InputStream is = new InputStream(file);
    byte [] buffer = new byte[1000];
    int count = 0;
    while (count = is.read(buffer) > 0) {
      // ...
    }
  } catch (IOException e) { ... }
}
```

## 133.一元前缀运算符不应重复

Unary prefix operators should not be repeated

操作符的不必要重复通常是拼写错误。没有必要写成`!!!i`when `!i`will do。

另一方面，重复增量和减量运算符可能是故意的，但这样做会混淆含义，应该简化。

此规则对以下序列提出了一个问题：`!`，`~`，`-`和`+`。

不合规代码示例

```
int i = 1;

int j = - - -i;  // Noncompliant; just use -i
int k = ~~~i;    // Noncompliant; same as i
int m = + +i;    // Noncompliant; operators are useless here

boolean b = false;
boolean c = !!!b;   // Noncompliant
```

合规解决方案

```
int i =  1;

int j = -i;
int k = ~i;
int m =  i;

boolean b = false;
boolean c = !b;
```

## 134.正则表达式字符类中应避免使用 Unicode 字素簇

Unicode Grapheme Clusters should be avoided inside regex character classes

将 Unicode[字素簇](https://unicode.org/glossary/#grapheme_cluster)（需要在多个[代码点](https://unicode.org/glossary/#code_point)中编码的字符）放置在正则表达式的字符类内时，这可能会导致意外行为。

例如，字素簇`c̈`需要两个代码点：一个用于`'c'`，后跟一个用于*变音符* 修饰符`'\u{0308}'`。如果放在字符类中，例如`[c̈]`，则正则表达式将认为字符类是枚举`[c\u{0308}]`。因此，它将匹配所有`'c'`未表示为单个代码点的*变音符*，这极不可能是预期的行为。

每次在正则表达式的字符类中使用 Unicode 字素簇时，此规则都会引发问题。

不合规代码示例

```
"cc̈d̈d".replaceAll("[c̈d̈]", "X"); // Noncompliant, print "XXXXXX" instead of expected "cXXd".
```

合规解决方案

```
"cc̈d̈d".replaceAll("c̈|d̈", "X"); // print "cXXd"
```

## 135.基于值的类不应用于锁定

Value-based classes should not be used for locking

根据文献，

> 如果程序试图区分对基于值的类的相等值的两个引用（无论是直接通过引用相等还是间接通过同步），都可能产生不可预测的结果……

这是因为基于值的类旨在作为值类型的包装器，而值类型将是 `struct`Java 未来版本中出现的类似原始的数据集合（类似于其他语言中的 s）。

> 基于值的类的实例…
>
> - 没有可访问的构造函数，而是通过工厂方法进行实例化，而工厂方法对返回实例的身份不做任何承诺；

这意味着您不能确定您是唯一一个尝试锁定基于值的类的任何给定实例的人，从而使您的代码面临争用和死锁问题。

在 Java 8 下，违反此规则可能不会真正破坏您的代码，但无法保证除此之外的行为。

当使用已知的基于值的类进行同步时，此规则会引发问题。这包括包中的所有类，`java.time` 但不包括； 备用日历 `Clock`的日期类`HijrahDate`、、、、；以及可选类：、、、。`JapaneseDate``MinguoDate``ThaiBuddhistDate``Optional``OptionalDouble``OptionalLong``OptionalInt`

**请注意**，当项目的`sonar.java.source`低于时，此规则将自动禁用`8`。

不合规代码示例

```
Optional<Foo> fOpt = doSomething();
synchronized (fOpt) {  // Noncompliant
  // ...
}
```

## 136.值不应该无意义地增加

Values should not be uselessly incremented

一个值如果被增加或减少但却没有被存储，那么最好的情况就是浪费代码，最坏的情况就是出现错误。

不合规代码示例

```
public int pickNumber() {
  int i = 0;
  int j = 0;

  i = i++; // Noncompliant; i is still zero

  return j++; // Noncompliant; 0 returned
}
```

合规解决方案

```
public int pickNumber() {
  int i = 0;
  int j = 0;

  i++;
  return ++j;
}
```

## 137.变量不应该自我赋值

Variables should not be self-assigned

没有理由将变量重新赋值给自身。要么此语句是多余的，应删除，要么重新赋值是一个错误，应该将其他值或变量改为赋值。

不合规代码示例

```
public void setName(String name) {
  name = name;
}
```

合规解决方案

```
public void setName(String name) {
  this.name = name;
}
```

## 138.不应使用周年（“YYYY”）作为日期格式

Week Year ("YYYY") should not be used for date formatting

在使用 或 格式化和解析日期时，很少有开发人员知道`Y`“Week year”和Year之间的区别。这可能是因为对于大多数日期，Week year 和 Year 是相同的，因此在一年的第一周或最后一周以外的任何时间进行测试都会为和产生相同的值。但在 12 月的最后一周和 1 月的第一周，您可能会得到意想不到的结果。`y``SimpleDateFormat``DateTimeFormatter``y``Y`

根据[Javadoc](http://docs.oracle.com/javase/8/docs/api/java/util/GregorianCalendar.html#week_year)：

> 星期年份与 WEEK_OF_YEAR 周期同步。第一周和最后一周（含）之间的所有周都具有相同的星期年份值。因此，星期年份的第一天和最后一天可能具有不同的日历年份值。
>
> 例如，1998 年 1 月 1 日是星期四。如果 getFirstDayOfWeek() 为 MONDAY 且 getMinimalDaysInFirstWeek() 为 4（ISO 8601 标准兼容设置），则 1998 年第 1 周开始于 1997 年 12 月 29 日，结束于 1998 年 1 月 4 日。1997 年日历年的最后三天的星期年份为 1998 年。但是，如果 getFirstDayOfWeek() 为 SUNDAY，则 1998 年第 1 周开始于 1998 年 1 月 4 日，结束于 1998 年 1 月 10 日；那么 1998 年的前三天是 1997 年第 53 周的一部分，其星期年份为 1997 年。

不合规代码示例

```
Date date = new SimpleDateFormat("yyyy/MM/dd").parse("2015/12/31");
String result = new SimpleDateFormat("YYYY/MM/dd").format(date);   //Noncompliant; yields '2016/12/31'
result = DateTimeFormatter.ofPattern("YYYY/MM/dd").format(date); //Noncompliant; yields '2016/12/31'
```

合规解决方案

```
Date date = new SimpleDateFormat("yyyy/MM/dd").parse("2015/12/31");
String result = new SimpleDateFormat("yyyy/MM/dd").format(date);   //Yields '2015/12/31' as expected
result = DateTimeFormatter.ofPattern("yyyy/MM/dd").format(date); //Yields '2015/12/31' as expected
```

例外

```
Date date = new SimpleDateFormat("yyyy/MM/dd").parse("2015/12/31");
String result = new SimpleDateFormat("YYYY-ww").format(date);  //compliant, 'Week year' is used along with 'Week of year'. result = '2016-01'
DateTimeFormatter.ofPattern("YYYY-ww").format(date); //compliant; yields '2016-01' as expected
```

## 139.零不应该是可能的分母

Zero should not be a possible denominator

如果除法或模运算的分母为零，则会导致致命错误。

使用`double`或时`float`不会引发致命错误，但会导致不寻常的结果，因此无论如何都应避免。

该规则支持原始的`int`、、以及和 。`long``double``float``BigDecimal``BigInteger`

不合规代码示例

```
void test_divide() {
  int z = 0;
  if (unknown()) {
    // ..
    z = 3;
  } else {
    // ..
  }
  z = 1 / z; // Noncompliant, possible division by zero
}
```

合规解决方案

```
void test_divide() {
  int z = 0;
  if (unknown()) {
    // ..
    z = 3;
  } else {
    // ..
    z = 1;
  }
  z = 1 / z;
}
```



# 二、漏洞

## 1.“ActiveMQConnectionFactory”不应容易受到恶意代码反序列化的攻击

"ActiveMQConnectionFactory" should not be vulnerable to malicious code deserialization

ActiveMQ 可以发送/接收 JMS 对象消息（在 ActiveMQ 上下文中称为 ObjectMessage），以符合 JMS 规范。在内部，ActiveMQ 依靠 Java 序列化机制来编组/解组消息负载。基于用户提供的数据进行反序列化可能会导致远程代码执行攻击，其中序列化数据的结构被更改以修改被反序列化的对象的行为。

为了限制成为此类攻击的受害者的风险，ActiveMQ 5.12.2+ 强制开发人员明确将可以使用 ObjectMessages 交换的包列入白名单。

不合规代码示例

```
ActiveMQConnectionFactory factory = new ActiveMQConnectionFactory("tcp://localhost:61616");
factory.setTrustAllPackages(true); // Noncompliant

ActiveMQConnectionFactory factory = new ActiveMQConnectionFactory("tcp://localhost:61616");
// no call to factory.setTrustedPackages(...);
```

合规解决方案

```
ActiveMQConnectionFactory factory = new ActiveMQConnectionFactory("tcp://localhost:61616");
factory.setTrustedPackages(Arrays.asList("org.mypackage1", "org.mypackage2"));
```

## 2.“HttpSecurity” URL 模式应正确排序

"HttpSecurity" URL patterns should be correctly ordered

方法上配置的 URL 模式`HttpSecurity.authorizeRequests()`将按照声明顺序进行考虑。很容易犯错误，在更严格的配置之前声明限制较少的配置。因此，需要检查“antMatchers”声明的顺序。`/**`如果声明了，则应该是最后一个。

此规则在以下情况下会出现问题：

- 一个模式前面是另一个以该模式结尾`**`且开头相同的模式。例如：`/page*-admin/db/**`在 `/page*-admin/**`
- 不带通配符的模式前面是另一个匹配的模式。例如：`/page-index/db`在`/page*/**`

不合规代码示例

```
  protected void configure(HttpSecurity http) throws Exception {
    http.authorizeRequests()
      .antMatchers("/resources/**", "/signup", "/about").permitAll() // Compliant
      .antMatchers("/admin/**").hasRole("ADMIN")
      .antMatchers("/admin/login").permitAll() // Noncompliant; the pattern "/admin/login" should appear before "/admin/**"
      .antMatchers("/**", "/home").permitAll()
      .antMatchers("/db/**").access("hasRole('ADMIN') and hasRole('DBA')") // Noncompliant; the pattern "/db/**" should occurs before "/**"
      .and().formLogin().loginPage("/login").permitAll().and().logout().permitAll();
  }
```

合规解决方案

```
  protected void configure(HttpSecurity http) throws Exception {
    http.authorizeRequests()
      .antMatchers("/resources/**", "/signup", "/about").permitAll() // Compliant
      .antMatchers("/admin/login").permitAll()
      .antMatchers("/admin/**").hasRole("ADMIN") // Compliant
      .antMatchers("/db/**").access("hasRole('ADMIN') and hasRole('DBA')")
      .antMatchers("/**", "/home").permitAll() // Compliant; "/**" is the last one
      .and().formLogin().loginPage("/login").permitAll().and().logout().permitAll();
  }
```

## 3.不应使用“HttpServletRequest.getRequestedSessionId()”

"HttpServletRequest.getRequestedSessionId()" should not be used

根据 Oracle Java API，该`HttpServletRequest.getRequestedSessionId()`方法：

> 返回客户端指定的会话 ID。这可能与此请求的当前有效会话的 ID 不同。如果客户端未指定会话 ID，则此方法返回 null。

它返回的会话 ID 要么在 cookie 中传输，要么在 URL 参数中传输，因此根据定义，没有什么可以阻止最终用户在 HTTP 请求中手动更新此会话 ID 的值。

以下是更新后的 HTTP 标头的示例：

```
获取/pageSomeWhere HTTP/1.1
主机：webSite.com
用户代理：Mozilla/5.0
Cookie：JSESSIONID=Hacked_Session_Value'''">
```

由于最终用户可以手动更改该值，因此请求中的会话 ID 应仅由 servlet 容器（例如 Tomcat 或 Jetty）使用，以查看该值是否与现有会话的 ID 匹配。如果不匹配，则应将用户视为未经身份验证。此外，此会话 ID 不应按原样记录，而应使用单向哈希来防止劫持活动会话。

不合规代码示例

```
if(isActiveSession(request.getRequestedSessionId()) ){
  ...
}
```

## 4.“SecureRandom” seeds 不应该是可预测的

"SecureRandom" seeds should not be predictable

该类`java.security.SecureRandom`提供了适用于加密的强随机数生成器 (RNG)。但是，用常数或其他可预测值作为seeds 会大大削弱它。一般来说，依靠实现提供的seeds 要安全得多 `SecureRandom`。

`SecureRandom.setSeed()`当或`SecureRandom(byte[])`被调用时，如果seeds 为以下之一，则此规则会出现问题：

- 常数
- 系统时间

不合规代码示例

```
SecureRandom sr = new SecureRandom();
sr.setSeed(123456L); // Noncompliant
int v = sr.next(32);

sr = new SecureRandom("abcdefghijklmnop".getBytes("us-ascii")); // Noncompliant
v = sr.next(32);
```

合规解决方案

```
SecureRandom sr = new SecureRandom();
int v = sr.next(32);
```

## 5.在用户身份验证期间应创建一个新会话

当攻击者可以强迫合法用户使用他知道的会话 ID 时，就会发生会话固定攻击。为了避免固定攻击，最好在用户每次进行身份验证时生成一个新会话，并删除/使现有会话（攻击者可能知道的会话）无效。

不合规代码示例

在 Spring Security 的上下文中，会话固定保护默认启用，但可以使用以下`sessionFixation().none()` 方法禁用：

```
@Override
protected void configure(HttpSecurity http) throws Exception {
   http.sessionManagement()
     .sessionFixation().none(); // Noncompliant: the existing session will continue
}
```

合规解决方案

在 Spring Security 的上下文中，可以按如下方式启用会话固定保护：

```
@Override
protected void configure(HttpSecurity http) throws Exception {
  http.sessionManagement()
     .sessionFixation().newSession(); // Compliant: a new session is created without any of the attributes from the old session being copied over

  // or

  http.sessionManagement()
     .sessionFixation().migrateSession(); // Compliant: a new session is created, the old one is invalidated and the attributes from the old session are copied over.
}
```

## 6.连接数据库时应使用安全密码

当依赖密码验证模式进行数据库连接时，应该选择安全的密码。

当使用空密码时，此规则会出现问题。

不合规代码示例

```
Connection conn = DriverManager.getConnection("jdbc:derby:memory:myDB;create=true", "login", "");
```

合规解决方案

```
String password = System.getProperty("database.password");
Connection conn = DriverManager.getConnection("jdbc:derby:memory:myDB;create=true", "login", password);
```

## 7.授权应基于强有力的决策

是否授予用户访问应用程序资源的权限应基于强有力的决策。例如，检查用户是否经过身份验证，是否具有正确的角色/权限。它还可能取决于用户的位置，或用户请求访问的日期和时间。

不合规代码示例

在 Spring-security Web 应用程序中：

- [当AccessDecisionVoter](https://docs.spring.io/spring-security/site/docs/4.0.x/apidocs/org/springframework/security/access/AccessDecisionVoter.html)`vote`类型的方法仅返回肯定决定（ ）或弃权决定（）时，该方法不合规：`ACCESS_GRANTED``ACCESS_ABSTAIN`

```
public class WeakNightVoter implements AccessDecisionVoter {
    @Override
    public int vote(Authentication authentication, Object object, Collection collection) {  // Noncompliant

      Calendar calendar = Calendar.getInstance();

      int currentHour = calendar.get(Calendar.HOUR_OF_DAY);

      if(currentHour >= 8 && currentHour <= 19) {
        return ACCESS_GRANTED; // Noncompliant
      }

      // when users connect during the night, do not make decision
      return ACCESS_ABSTAIN; // Noncompliant
    }
}
```

- [当PermissionEvaluator](https://docs.spring.io/spring-security/site/docs/4.2.13.RELEASE/apidocs/org/springframework/security/access/PermissionEvaluator.html)`hasPermission`类型的方法不返回以下内容时，它不符合要求：`false`

```
public class MyPermissionEvaluator implements PermissionEvaluator {
    @Override
    public boolean hasPermission(Authentication authentication, Object targetDomainObject, Object permission) {
        //Getting subject
        Object user = authentication.getPrincipal();

        if(user.getRole().equals(permission)) {
              return true; // Noncompliant
        }

        return true;  // Noncompliant
    }
}
```

合规解决方案

在 Spring-security Web 应用程序中：

- [AccessDecisionVoter](https://docs.spring.io/spring-security/site/docs/4.0.x/apidocs/org/springframework/security/access/AccessDecisionVoter.html)`vote`类型的方法应该返回否定决定（）：`ACCESS_DENIED`

```
public class StrongNightVoter implements AccessDecisionVoter {
    @Override
    public int vote(Authentication authentication, Object object, Collection collection) {

      Calendar calendar = Calendar.getInstance();

      int currentHour = calendar.get(Calendar.HOUR_OF_DAY);

      if(currentHour >= 8 && currentHour <= 19) {
        return ACCESS_GRANTED;
      }

      // users are not allowed to connect during the night
      return ACCESS_DENIED; // Compliant
    }
}
```

- [PermissionEvaluator](https://docs.spring.io/spring-security/site/docs/4.2.13.RELEASE/apidocs/org/springframework/security/access/PermissionEvaluator.html)`hasPermission`类型的方法应该返回：`false`

```
public class MyPermissionEvaluator implements PermissionEvaluator {
    @Override
    public boolean hasPermission(Authentication authentication, Object targetDomainObject, Object permission) {
        //Getting subject
        Object user = authentication.getPrincipal();

        if(user.getRole().equals(permission)) {
              return true;
        }

        return false; // Compliant
    }
}
```

例外

当方法抛出异常时不会报告任何问题，因为它可能用于指示强有力的决定。

## 8.不应使用基本身份验证

Basic authentication should not be used

基本身份验证的唯一混淆方法是 Base64 编码。由于 Base64 编码很容易被识别和逆向，因此它只能为用户提供最薄弱的保护，因此不应使用。

不合规代码示例

```
// Using HttpPost from Apache HttpClient
String encoding = Base64Encoder.encode ("login:passwd");
org.apache.http.client.methods.HttpPost httppost = new HttpPost(url);
httppost.setHeader("Authorization", "Basic " + encoding);  // Noncompliant

or

// Using HttpURLConnection
String encoding = Base64.getEncoder().encodeToString(("login:passwd").getBytes(‌"UTF‌-8"));
HttpURLConnection conn = (HttpURLConnection) url.openConnection();
conn.setRequestMethod("POST");
conn.setDoOutput(true);
conn.setRequestProperty("Authorization", "Basic " + encoding); // Noncompliant
```

## 9.密码算法应该是健壮的

[强密码算法](https://en.wikipedia.org/wiki/Strong_cryptography)是抗密码分析的加密系统，它们不易受到诸如暴力攻击等众所周知的攻击。

一般建议只使用经过密码社区严格测试和推广的密码算法。

更具体地说，对于分组密码，不建议使用块大小小于 128 位的算法。

不合规代码示例

```
import javax.crypto.Cipher;
import java.security.NoSuchAlgorithmException;
import javax.crypto.NoSuchPaddingException;

public class test {

    public static void main(String[] args) {
      try
      {
        Cipher c1 = Cipher.getInstance("DES"); // Noncompliant: DES works with 56-bit keys allow attacks via exhaustive search
        Cipher c7 = Cipher.getInstance("DESede"); // Noncompliant: Triple DES is vulnerable to meet-in-the-middle attack
        Cipher c13 = Cipher.getInstance("RC2"); // Noncompliant: RC2 is vulnerable to a related-key attack
        Cipher c19 = Cipher.getInstance("RC4"); // Noncompliant: vulnerable to several attacks (see https://en.wikipedia.org/wiki/RC4#Security)
        Cipher c25 = Cipher.getInstance("Blowfish"); // Noncompliant: Blowfish use a 64-bit block size makes it vulnerable to birthday attacks

        NullCipher nc = new NullCipher(); // Noncompliant: the NullCipher class provides an "identity cipher" one that does not transform or encrypt the plaintext in any way.
      }
      catch(NoSuchAlgorithmException|NoSuchPaddingException e)
      {
      }
    }
}
```

合规解决方案

```
import javax.crypto.Cipher;
import java.security.NoSuchAlgorithmException;
import javax.crypto.NoSuchPaddingException;

public class test {

    public static void main(String[] args) {
      try
      {
        Cipher c31 = Cipher.getInstance("AES/GCM/NoPadding"); // Compliant
      }
      catch(NoSuchAlgorithmException|NoSuchPaddingException e)
      {
      }
    }
}
```

## 10.密码块链接 IV 应该是不可预测的

Cipher Block Chaining IVs should be unpredictable

使用密码块链接 (CBC) 模式加密数据时，会使用初始化向量 (IV) 来随机化加密，即在给定密钥下，相同的明文并不总是产生相同的密文。IV 不需要保密，但应该是不可预测的，以避免“选择明文攻击”。

为了生成初始化向量，NIST 建议使用安全随机数生成器。

不合规代码示例

```
public void encrypt(String key, String plainText) throws GeneralSecurityException {
    byte[] bytesIV = "7cVgr5cbdCZVw5WY".getBytes(StandardCharsets.UTF_8); // secondary

    GCMParameterSpec iv = new GCMParameterSpec(128,bytesIV);  // secondary
    SecretKeySpec skeySpec = new SecretKeySpec(key.getBytes(StandardCharsets.UTF_8), "AES");

    Cipher cipher = Cipher.getInstance("AES/CBC/NoPadding");
    cipher.init(Cipher.ENCRYPT_MODE, skeySpec, iv); // Noncompliant
  }
```

合规解决方案

```
public void encrypt(String key, String plainText) throws GeneralSecurityException {
    SecureRandom random = new SecureRandom();
    byte[] bytesIV = new byte[16];
    random.nextBytes(bytesIV); // Random initialization vector

    GCMParameterSpec iv = new GCMParameterSpec(128, bytesIV);
    SecretKeySpec skeySpec = new SecretKeySpec(key.getBytes(StandardCharsets.UTF_8), "AES");

    Cipher cipher = Cipher.getInstance("AES/CBC/NoPadding");
    cipher.init(Cipher.ENCRYPT_MODE, skeySpec, iv);
  }
```

## 11.计数器模式初始化向量不应重复使用

Counter Mode initialization vectors should not be reused

使用计数器 (CTR) 派生的分组密码操作模式加密数据时，必须避免重复使用给定密钥的相同初始化向量 (IV)，这种 IV 称为“随机数”（仅使用一次的数字）。Galois/计数器 (GCM) 和计数器与密码块链接消息认证码 (CCM) 都是基于 CTR 的操作模式。

攻击者只要知道一个明文（原始内容）和密文（加密内容）对，就能检索使用相同 IV 和密钥生成的任何其他密文的对应明文。它还通过将密钥恢复降级为更简单的多项式求根问题，大大降低了密钥恢复的计算复杂度。

使用 GCM 时，NIST 建议使用“确定性”方法生成 96 位长度的随机数，或使用“随机位生成器 (RBG)”生成至少 96 位长度的随机数。“确定性”构造涉及一个计数器，该计数器会在每个加密过程中递增。顾名思义，“RBG”构造使用随机位生成器生成随机数。使用“基于 RBG”方法的冲突概率（随机数密钥对重用）需要更短的密钥轮换周期，每个密钥最多调用 2^32 次。

不合规代码示例

```
public void encrypt(byte[] key, byte[] ptxt) {
    byte[] bytesIV = "7cVgr5cbdCZV".getBytes("UTF-8"); // The initialization vector is a static value

    GCMParameterSpec gcmSpec    = new GCMParameterSpec(128, nonce); // The initialization vector is configured here
    SecretKeySpec keySpec       = new SecretKeySpec(key, "AES");

    Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
    cipher.init(Cipher.ENCRYPT_MODE, keySpec, iv);  // Noncompliant
}
```

合规解决方案

```
public void encrypt(byte[] key, byte[] ptxt) {
    SecureRandom random = new SecureRandom();
    byte[] bytesIV = new byte[12];
    random.nextBytes(bytesIV); // Random 96 bit IV

    GCMParameterSpec gcmSpec    = new GCMParameterSpec(128, nonce);
    SecretKeySpec keySpec       = new SecretKeySpec(key, "AES");

    Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
    cipher.init(Cipher.ENCRYPT_MODE, keySpec, iv);
}
```

## 12.凭证不应硬编码

Credentials should not be hard-coded

您的代码中发现了一个硬编码的秘密。您应该快速列出此秘密的使用位置，撤销它，然后在使用它的每个系统中进行更改。

密码、机密和任何类型的凭证只能用于验证单个实体（个人或系统）。

如果您允许第三方以另一个系统或个人的身份进行身份验证，他们可能会冒充合法身份并破坏组织内的信任。
冒充是否恶意并不重要：无论哪种情况，这都是对系统的明显信任破坏，因为相关系统会错误地认为经过身份验证的实体就是其声称的那个人。
后果可能是灾难性的。

在代码库中以纯文本形式保存凭证相当于与有权访问源代码和运行时服务器的任何人共享该密码。
因此，这是一种背信弃义的行为，因为这些人有能力冒充他人。

机密管理服务是存储凭证和保护与其相关身份的最有效工具。
云提供商和本地服务可用于此目的。

如果无法将凭据存储在秘密数据管理服务中，请遵循以下准则：

- 请勿将凭证存储在过多人可以访问的文件中。
  - 例如，不在代码中、不在电子表格中、不在便签上、也不在共享驱动器上。
- 使用生产操作系统保护密码访问控制。
  - 例如，在用 chmod 和 chown 限制和保护权限的文件中。

不合规代码示例

```
import org.h2.security.SHA256;

String inputString = "s3cr37";
byte[] key         = inputString.getBytes();

SHA256.getHMAC(key, message);  // Noncompliant
```

合规解决方案

使用 [AWS Secrets Manager](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/secretsmanager):

```
import software.amazon.awssdk.services.secretsmanager.SecretsManagerClient;
import software.amazon.awssdk.services.secretsmanager.model.GetSecretValueRequest;
import software.amazon.awssdk.services.secretsmanager.model.GetSecretValueResponse;
import org.h2.security.SHA256;

public static void doSomething(SecretsManagerClient secretsClient, String secretName) {
  GetSecretValueRequest valueRequest = GetSecretValueRequest.builder()
    .secretId(secretName)
    .build();

  GetSecretValueResponse valueResponse = secretsClient.getSecretValue(valueRequest);
  String secret                        = valueResponse.secretString();

  byte[] key = secret.getBytes();
  SHA256.getHMAC(key, message);
}
```

使用 [Azure Key Vault Secret](https://docs.microsoft.com/en-us/azure/key-vault/secrets/quick-create-java?tabs=azure-cli):

```
import com.azure.identity.DefaultAzureCredentialBuilder;
import com.azure.security.keyvault.secrets.SecretClient;
import com.azure.security.keyvault.secrets.SecretClientBuilder;
import com.azure.security.keyvault.secrets.models.KeyVaultSecret;
import org.h2.security.SHA256;

public static void doSomething(SecretClient secretClient, String secretName) {
  KeyVaultSecret retrievedSecret = secretClient.getSecret(secretName);
  String secret = retrievedSecret.getValue();

  byte[] key = secret.getBytes();
  SHA256.getHMAC(key, message);
}
```

## 13.加密密钥应稳健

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

不合规代码示例

```
KeyPairGenerator keyPairGen1 = KeyPairGenerator.getInstance("RSA");
keyPairGen1.initialize(1024); // Noncompliant

KeyPairGenerator keyPairGen5 = KeyPairGenerator.getInstance("EC");
ECGenParameterSpec ecSpec1 = new ECGenParameterSpec("secp112r1"); // Noncompliant
keyPairGen5.initialize(ecSpec1);

KeyGenerator keyGen1 = KeyGenerator.getInstance("AES");
keyGen1.init(64); // Noncompliant
```

合规解决方案

```
KeyPairGenerator keyPairGen6 = KeyPairGenerator.getInstance("RSA");
keyPairGen6.initialize(2048); // Compliant

KeyPairGenerator keyPairGen5 = KeyPairGenerator.getInstance("EC");
ECGenParameterSpec ecSpec10 = new ECGenParameterSpec("secp256r1"); // compliant
keyPairGen5.initialize(ecSpec10);

KeyGenerator keyGen2 = KeyGenerator.getInstance("AES");
keyGen2.init(128); // Compliant
```

## 14.加密算法应与安全模式和填充方案一起使用

加密算法应在适当的情况下使用安全模式和填充方案，以保证数据的机密性和完整性。

- 对于分组密码加密算法（例如 AES）：
  - ECB（电子密码本）密码模式不提供严格的消息保密性：在给定密钥下，任何给定的明文块始终会被加密为相同的密文块。切勿使用此模式。
  - CBC（密码块链接）模式本身仅提供数据机密性。此密码模式与填充一起使用时也容易受到[填充预言攻击](https://en.wikipedia.org/wiki/Padding_oracle_attack)。将 CBC 与消息认证代码一起使用可以提供数据完整性，并应能防止此类攻击。在实践中，该实现存在许多缺陷，建议完全避免使用带填充的 CBC。
  - 建议使用 GCM（Galois 计数器模式）模式，该模式[在内部](https://en.wikipedia.org/wiki/Galois/Counter_Mode#Mathematical_basis)使用零/无填充方案，因为它旨在提供数据真实性（完整性）和机密性。其他类似模式包括 CCM、CWC、EAX、IAPM 和 OCB。
- 对于RSA加密算法，推荐的填充方案是OAEP。

不合规代码示例

```
Cipher.getInstance("AES"); // Noncompliant: by default ECB mode is chosen
Cipher.getInstance("AES/ECB/NoPadding"); // Noncompliant: ECB doesn't provide serious message confidentiality

Cipher.getInstance("AES/CBC/PKCS5Padding"); // Noncompliant: Vulnerable to Padding Oracle attacks

Cipher.getInstance("RSA/None/NoPadding"); // Noncompliant: RSA without OAEP padding scheme is not recommended
```

合规解决方案

```
Cipher.getInstance("AES/GCM/NoPadding");

Cipher.getInstance("RSA/None/OAEPWITHSHA-256ANDMGF1PADDING");
// or the ECB mode can be used for RSA when "None" is not available with the security provider used - in that case, ECB will be treated as "None" for RSA.
Cipher.getInstance("RSA/ECB/OAEPWITHSHA-256ANDMGF1PADDING");
```

## 15.servlet 方法不应抛出异常

例外 should not be thrown from servlet methods

即使 servlet 中的方法签名包括`throws IOException, ServletException`，抛出此类异常也不是个好主意。无法捕获 servlet 中的异常可能会使系统处于易受攻击的状态，可能会导致拒绝服务攻击或敏感信息泄露，因为当 servlet 抛出异常时，servlet 容器通常会将调试信息发回给用户。而这些信息对攻击者来说可能非常有价值。

此规则检查名为“do*”的方法中的所有异常是否在 servlet 类中明确处理。

不合规代码示例

```
public void doGet(HttpServletRequest request, HttpServletResponse response)
  throws IOException, ServletException {
  String ip = request.getRemoteAddr();
  InetAddress addr = InetAddress.getByName(ip); // Noncompliant; getByName(String) throws UnknownHostException
  //...
}
```

合规解决方案

```
public void doGet(HttpServletRequest request, HttpServletResponse response)
  throws IOException, ServletException {
  try {
    String ip = request.getRemoteAddr();
    InetAddress addr = InetAddress.getByName(ip);
    //...
  }
  catch (UnknownHostException uhex) {
    //...
  }
}
```

## 16.哈希应该包含不可预测的盐

Hashes should include an unpredictable salt

在密码学中，“盐”是散列密码时包含的额外数据。这让破解变得`rainbow-table attacks`更加困难。使用没有不可预测盐的加密散列函数会增加攻击者在预先计算的散列（称为）数据库中成功找到散列值的可能性`rainbow-tables`。

此规则在将专门为散列密码而设计的散列函数（例如`PBKDF2`）与非随机、重复使用或太短的盐值一起使用时会引起问题。它不会在基本散列算法（例如或）上引发问题`sha1`，`md5` 因为它们不应用于散列密码。

推荐的安全编码实践

- 使用散列函数生成自己的安全盐或生成至少 16 字节的安全随机值。
- 盐值应与用户密码唯一对应。

不合规代码示例

下面，散列密码使用可预测的盐：

```
byte[] salt = "notrandom".getBytes();

PBEParameterSpec cipherSpec = new PBEParameterSpec(salt, 10000); // Noncompliant, predictable salt
PBEKeySpec spec = new PBEKeySpec(chars, salt, 10000, 256); // Noncompliant, predictable salt
```

合规解决方案

用于`java.security.SecureRandom`生成不可预测的盐：

```
SecureRandom random = new SecureRandom();
byte[] salt = new byte[16];
random.nextBytes(salt);

PBEParameterSpec cipherSpec = new PBEParameterSpec(salt, 10000); // Compliant
PBEKeySpec spec = new PBEKeySpec(chars, salt, 10000, 256); // Compliant
```

## 17.不应使用不安全的临时文件创建方法

Insecure temporary file creation methods should not be used

使用`File.createTempFile`作为创建临时目录的第一步会导致竞争条件，并且本质上不可靠且不安全。相反，`Files.createTempDirectory`应使用 (Java 7+)。

当立即执行以下步骤时，此规则会出现问题：

- 致电`File.createTempFile`
- 删除结果文件
- 调用`mkdir`File 对象

**请注意**，当项目的`sonar.java.source`低于时，此规则将自动禁用

不合规代码示例

```
File tempDir;
tempDir = File.createTempFile("", ".");
tempDir.delete();
tempDir.mkdir();  // Noncompliant
```

合规解决方案

```
Path tempPath = Files.createTempDirectory("");
File tempDir = tempPath.toFile();
```

## 18.JWT 应该用强密码算法进行签名和验证

JWT should be signed and verified with strong cipher algorithms

如果 JSON Web Token (JWT) 未使用强密码算法进行签名（或根本没有签名），攻击者可以伪造它并冒充用户身份。

- 不要使用`none`算法来签名或者验证令牌的有效性。
- 请勿使用未验证其签名的令牌。

不合规代码示例

使用[jwtk/Java JWT](https://github.com/jwtk/jjwt)库（验证签名的令牌（包含 JWS）不要使用该 `parse`方法，因为如果提供了未签名的令牌，它不会引发异常）：

```
// Signing:
io.jsonwebtoken.Jwts.builder() // Noncompliant, token is not signed.
  .setSubject(USER_LOGIN)
  .compact();
// Verifying:
io.jsonwebtoken.Jwts.parser().setSigningKey(SECRET_KEY).parse(token).getBody(); // Noncompliant
```

使用[auth0/Java JWT](https://github.com/auth0/java-jwt)库：

```
// Signing:
com.auth0.jwt.JWT.create()
  .withSubject(SUBJECT)
  .sign(Algorithm.none()); // Noncompliant, use only strong cipher algorithms when signing this JWT.
// Verifying:
JWTVerifier nonCompliantVerifier = com.auth0.jwt.JWT.require(Algorithm.none()) // Noncompliant
  .withSubject(LOGIN)
  .build();
```

合规解决方案

使用[Java JWT](https://github.com/jwtk/jjwt)库（验证签名的令牌（包含 JWS）使用的`parseClaimsJws` 方法，如果提供了未签名的令牌则会引发异常）：

```
// Signing:
Jwts.builder() // Compliant
  .setSubject(USER_LOGIN)
  .signWith(SignatureAlgorithm.HS256, SECRET_KEY)
  .compact();
// Verifying:
Jwts.parser().setSigningKey(SECRET_KEY).parseClaimsJws(token).getBody(); // Compliant
```

使用[auth0/Java JWT](https://github.com/auth0/java-jwt)库

```
// Signing:
JWT.create()
  .withSubject(SUBJECT)
  .sign(Algorithm.HMAC256(SECRET_KEY)); // Compliant
// Verifying:
JWTVerifier nonCompliantVerifier = JWT.require(Algorithm.HMAC256(SECRET_KEY)) // Compliant
  .withSubject(LOGIN)
  .build();
```

## 19.LDAP 连接应该经过身份验证

LDAP connections should be authenticated

LDAP 客户端使用“绑定请求”向 LDAP 服务器进行身份验证，其中包括一种[简单的身份验证方法](https://ldapwiki.com/wiki/Simple Authentication)。

LDAP 中的简单身份验证可以采用三种不同的机制：

- 通过使用零长度的用户名和密码值执行绑定请求来实现*匿名身份验证机制。*
- 通过使用零长度密码值执行绑定请求来实现*未经身份验证的身份验证机制。*
- 通过使用非零长度的密码值执行绑定请求来实现*名称/密码身份验证机制。*

匿名绑定和未经身份验证的绑定允许无需提供密码即可访问 LDAP 目录中的信息，因此强烈不建议使用它们。

不合规代码示例

`Context.SECURITY_AUTHENTICATION`当创建 LDAP 连接并将其设置为 时，此规则会引发问题`"none"`。

```
// Set up the environment for creating the initial context
Hashtable<String, Object> env = new Hashtable<String, Object>();
env.put(Context.INITIAL_CONTEXT_FACTORY, "com.sun.jndi.ldap.LdapCtxFactory");
env.put(Context.PROVIDER_URL, "ldap://localhost:389/o=JNDITutorial");

// Use anonymous authentication
env.put(Context.SECURITY_AUTHENTICATION, "none"); // Noncompliant

// Create the initial context
DirContext ctx = new InitialDirContext(env);
```

合规解决方案

```
// Set up the environment for creating the initial context
Hashtable<String, Object> env = new Hashtable<String, Object>();
env.put(Context.INITIAL_CONTEXT_FACTORY, "com.sun.jndi.ldap.LdapCtxFactory");
env.put(Context.PROVIDER_URL, "ldap://localhost:389/o=JNDITutorial");

// Use simple authentication
env.put(Context.SECURITY_AUTHENTICATION, "simple");
env.put(Context.SECURITY_PRINCIPAL, "cn=S. User, ou=NewHires, o=JNDITutorial");
env.put(Context.SECURITY_CREDENTIALS, getLDAPPassword());

// Create the initial context
DirContext ctx = new InitialDirContext(env);
```

## 20.移动数据库加密密钥不应泄露

Mobile database encryption keys should not be disclosed

在本地存储数据是移动应用程序的常见任务。有许多方便的解决方案允许持久存储数据，例如 SQLiteDatabase 和 Realm。这些系统可以用密钥初始化，以便以加密方式存储数据。

加密密钥应保持秘密，不应在应用程序中进行硬编码，因为这意味着：

- 所有用户都将使用相同的加密密钥。
- 任何能够访问源代码或应用程序二进制代码的人都会知道加密密钥。
- 数据库中加密存储的数据将不受保护。

提供密钥来加密和解密数据库的方法有很多种。最方便的方法之一是依靠 `EncryptedSharedPreferences`存储加密密钥。它也可以由应用程序用户动态提供或从远程服务器获取。

不合规代码示例

[SQLCipher](https://www.zetetic.net/sqlcipher/sqlcipher-for-android/)

```
String key = "gb09ym9ydoolp3w886d0tciczj6ve9kszqd65u7d126040gwy86xqimjpuuc788g";
SQLiteDatabase db = SQLiteDatabase.openOrCreateDatabase("test.db", key, null); // Noncompliant
```

[Realm](https://github.com/realm/realm-java/)

```
String key = "gb09ym9ydoolp3w886d0tciczj6ve9kszqd65u7d126040gwy86xqimjpuuc788g";
RealmConfiguration config = new RealmConfiguration.Builder();
    .encryptionKey(key.toByteArray()) // Noncompliant
    .build();
Realm realm = Realm.getInstance(config);
```

合规解决方案

[SQLCipher](https://www.zetetic.net/sqlcipher/sqlcipher-for-android/)

```
SQLiteDatabase db = SQLiteDatabase.openOrCreateDatabase("test.db", getKey(), null);
```

[Realm](https://github.com/realm/realm-java/)

```
RealmConfiguration config = new RealmConfiguration.Builder()
    .encryptionKey(getKey())
    .build();
Realm realm = Realm.getInstance(config);
```

## 21.应配置 OpenSAML2 以防止身份验证绕过

OpenSAML2 should be configured to prevent authentication bypass

2018 年，Duo Security 发现了一个影响基于 SAML 的单点登录 (SSO) 系统的新漏洞类别，并导致以下漏洞被披露：[CVE-2017-11427](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2017-11427)、[CVE-2017-11428](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2017-11428)、[CVE-2017-11429](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2017-11429)、[CVE-2017-11430](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2017-11430)、[CVE-2018-0489](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2018-0489)、[CVE-2018-7340](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2018-7340)。

通过特制的`<SAMLResponse>`文件，已经使用自己的帐户访问 SAML 系统的攻击者可以绕过身份验证机制并以其他用户的身份进行身份验证。

这是因为 SAML 协议依赖于 XML 格式以及底层 XML 解析器如何解释 XML 注释。

如果攻击者设法使用`<NameID>`XML 注释更改标识经过身份验证的用户的字段，他就可以利用此漏洞。

以下是潜在有效载荷的一个例子：

```
<SAML响应>
  [...]
  <主题>
    <NameID>admin@domain.com<!---->.evil.com</NameID>
  </主题>
  [...]
</SAML响应>
```

攻击者将设法使用帐户“admin@domain.com.evil.com”生成有效的 <SAMLResponse> 内容。他将使用 XML 注释对其进行修改，最终以“admin@domain.com”的身份进行身份验证。为了防止使用依赖 OpenSAML2 的 Spring Security SAML 的应用程序出现此漏洞，应通过将属性`ignoreComments`设置为 来忽略 XML 注释`true`。

不合规代码示例

```
import org.opensaml.xml.parse.BasicParserPool;
import org.opensaml.xml.parse.ParserPool;
import org.opensaml.xml.parse.StaticBasicParserPool;

public ParserPool parserPool() {
  StaticBasicParserPool staticBasicParserPool = new StaticBasicParserPool();
  staticBasicParserPool.setIgnoreComments(false); // Noncompliant: comments are not ignored during parsing opening the door to exploit the vulnerability
  return staticBasicParserPool;
}
public ParserPool parserPool() {
  BasicParserPool basicParserPool = new BasicParserPool();
  basicParserPool.setIgnoreComments(false); // Noncompliant
  return basicParserPool;
}
```

合规解决方案

```
public ParserPool parserPool() {
  return new StaticBasicParserPool(); // Compliant: "ignoreComments" is set to "true" in StaticBasicParserPool constructor
}
public ParserPool parserPool() {
  return new BasicParserPool();  // Compliant: "ignoreComments" is set to "true" in BasicParserPool constructor
}
```

## 22.密码不应以纯文本或快速哈希算法存储

Passwords should not be stored in plain-text or with a fast hashing algorithm

 用户密码绝不应该以明文形式存储，而应该使用安全算法生成哈希值：

- 不易受到`brute force attacks`……
- 不易受到影响`collision attacks`（参见规则 s4790）。
- 并应在密码中添加盐以降低风险`rainbow table attacks`（参见规则s2053）。

当密码以明文形式存储或使用易受攻击的哈希算法时，此规则会引发问题`bruce force attacks`。这些算法（如`md5`或函数）可以快速计算哈希值，因此暴力攻击是可能的（更容易耗尽所有可能密码的整个空间），尤其是使用 GPU、FPGA 或 ASIC 等硬件时。建议使用`SHA-family`现代密码哈希算法，例如`bcrypt`、`PBKDF2`或。`argon2`

不合规代码示例

```
@Autowired
public void configureGlobal(AuthenticationManagerBuilder auth, DataSource dataSource) throws Exception {
  auth.jdbcAuthentication()
    .dataSource(dataSource)
    .usersByUsernameQuery("SELECT * FROM users WHERE username = ?")
    .passwordEncoder(new StandardPasswordEncoder()); // Noncompliant

  // OR
  auth.jdbcAuthentication()
    .dataSource(dataSource)
    .usersByUsernameQuery("SELECT * FROM users WHERE username = ?"); // Noncompliant; default uses plain-text

  // OR
  auth.userDetailsService(...); // Noncompliant; default uses plain-text
  // OR
  auth.userDetailsService(...).passwordEncoder(new StandardPasswordEncoder()); // Noncompliant
}
```

合规解决方案

```
@Autowired
public void configureGlobal(AuthenticationManagerBuilder auth, DataSource dataSource) throws Exception {
  auth.jdbcAuthentication()
    .dataSource(dataSource)
    .usersByUsernameQuery("Select * from users where username=?")
    .passwordEncoder(new BCryptPasswordEncoder());

  // or
  auth.userDetailsService(null).passwordEncoder(new BCryptPasswordEncoder());
}
```

## 23.持久实体不应用作“@RequestMapping”方法的参数

Persistent entities should not be used as arguments of "@RequestMapping" methods

一方面，Spring MVC 自动将请求参数绑定到用 注释的方法的 bean 上 `@RequestMapping`。由于此自动绑定功能，可以在 `@RequestMapping`注释方法的参数上输入一些意外字段。

另一方面，持久对象（`@Entity`或`@Document`）链接到底层数据库并由持久性框架（例如 Hibernate、JPA 或 Spring Data MongoDB）自动更新。

这两个事实结合在一起可能会导致恶意攻击：如果将持久对象用作带有注释的方法的参数 `@RequestMapping`，则可以通过特制的用户输入将意外字段的内容更改为数据库。

因此， 应避免使用`@Entity`或`@Document`对象作为带有注释的方法的参数。`@RequestMapping`

除此之外，该规则还考虑了Spring Framework 4.3中引入`@RequestMapping`的注释：`@GetMapping`，，，，， 。`@PostMapping``@PutMapping``@DeleteMapping``@PatchMapping`

不合规代码示例

```
import javax.persistence.Entity;

@Entity
public class Wish {
  Long productId;
  Long quantity;
  Client client;
}

@Entity
public class Client {
  String clientId;
  String name;
  String password;
}

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.RequestMapping;

@Controller
public class WishListController {

  @PostMapping(path = "/saveForLater")
  public String saveForLater(Wish wish) {
    session.save(wish);
  }

  @RequestMapping(path = "/saveForLater", method = RequestMethod.POST)
  public String saveForLater(Wish wish) {
    session.save(wish);
  }
}
```

合规解决方案

```
public class WishDTO {
  Long productId;
  Long quantity;
  Long clientId;
}

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.RequestMapping;

@Controller
public class PurchaseOrderController {

  @PostMapping(path = "/saveForLater")
  public String saveForLater(WishDTO wish) {
    Wish persistentWish = new Wish();
    // do the mapping between "wish" and "persistentWish"
    [...]
    session.save(persistentWish);
  }

  @RequestMapping(path = "/saveForLater", method = RequestMethod.POST)
  public String saveForLater(WishDTO wish) {
    Wish persistentWish = new Wish();
    // do the mapping between "wish" and "persistentWish"
    [...]
    session.save(persistentWish);
  }
}
```

例外

当参数从 Spring Framework 注释时，不会报告任何问题`@PathVariable`，因为查找将通过 id 完成，因此无法在客户端伪造对象。

## 24.SSL/TLS 连接期间应验证服务器证书

Server certificates should be verified during SSL/TLS connections

验证 X.509 证书对于创建不易受到中间人攻击的安全 SSL/TLS 会话至关重要。

证书链验证包括以下步骤：

- 该证书由其父证书颁发机构或系统信任的根CA颁发。
- 每个 CA 都被允许颁发证书。
- 链中的每个证书都未过期。

当 X509TrustManager 的实现不控制证书的有效性（即：不引发异常）时，此规则会引发问题。`X509TrustManager`通常会创建接口的空实现来禁用证书验证。正确的解决方案是提供适当的信任存储。

不合规代码示例

```
class TrustAllManager implements X509TrustManager {

    @Override
    public void checkClientTrusted(X509Certificate[] chain, String authType) throws CertificateException {  // Noncompliant, nothing means trust any client
    }

    @Override
    public void checkServerTrusted(X509Certificate[] chain, String authType) throws CertificateException { // Noncompliant, this method never throws exception, it means trust any server
        LOG.log(Level.SEVERE, ERROR_MESSAGE);
    }

    @Override
    public X509Certificate[] getAcceptedIssuers() {
        return null;
    }
}
```

## 25.在 SSL/TLS 连接期间应验证服务器主机名

Server hostnames should be verified during SSL/TLS connections

为了建立不易受到中间人攻击的 SSL/TLS 连接，必须确保服务器提供正确的证书。

证书的主机名特定数据应与服务器主机名匹配。

不建议通过实现自定义主机名验证来重新发明轮子。

TLS/SSL 库提供了应使用的内置主机名验证功能。

此规则在以下情况下会出现问题：

- `HostnameVerifier.verify()`方法总是返回`true`
- JavaMail`javax.mail.Session`是`Properties`使用没有 `mail.smtp.ssl.checkserveridentity`或`mail.smtps.ssl.checkserveridentity`没有配置的对象创建的`true`
- Apache Common Emails`org.apache.commons.mail.SimpleEmail`可以与`setSSLOnConnect(true)`或 `setStartTLSEnabled(true)`不`setStartTLSRequired(true)`与以下调用一起使用`setSSLCheckServerIdentity(true)`

不合规代码示例

```
URL url = new URL("https://example.org/");
HttpsURLConnection urlConnection = (HttpsURLConnection)url.openConnection();
urlConnection.setHostnameVerifier(new HostnameVerifier() {
  @Override
  public boolean verify(String requestedHost, SSLSession remoteServerSession) {
    return true;  // Noncompliant
  }
});
InputStream in = urlConnection.getInputStream();
```

SimpleEmail example:

```
Email email = new SimpleEmail();
email.setSmtpPort(465);
email.setAuthenticator(new DefaultAuthenticator(username, password));
email.setSSLOnConnect(true); // Noncompliant; setSSLCheckServerIdentity(true) should also be called before sending the email
email.send();
```

JavaMail’s example:

```
Properties props = new Properties();
props.put("mail.smtp.host", "smtp.gmail.com");
props.put("mail.smtp.socketFactory.port", "465");
props.put("mail.smtp.socketFactory.class", "javax.net.ssl.SSLSocketFactory"); // Noncompliant; Session is created without having "mail.smtp.ssl.checkserveridentity" set to true
props.put("mail.smtp.auth", "true");
props.put("mail.smtp.port", "465");
Session session = Session.getDefaultInstance(props, new javax.mail.Authenticator() {
  protected PasswordAuthentication getPasswordAuthentication() {
    return new PasswordAuthentication("username@gmail.com", "password");
  }
});
```

合规解决方案

```
URL url = new URL("https://example.org/");
HttpsURLConnection urlConnection = (HttpsURLConnection)url.openConnection();
// Compliant; Use the default HostnameVerifier
InputStream in = urlConnection.getInputStream();
```

SimpleEmail example:

```
Email email = new SimpleEmail();
email.setSmtpPort(465);
email.setAuthenticator(new DefaultAuthenticator(username, password));
email.setSSLOnConnect(true);
email.setSSLCheckServerIdentity(true); // Compliant
email.send();
```

JavaMail’s example:

```
Properties props = new Properties();
props.put("mail.smtp.host", "smtp.gmail.com");
props.put("mail.smtp.socketFactory.port", "465");
props.put("mail.smtp.socketFactory.class", "javax.net.ssl.SSLSocketFactory");
props.put("mail.smtp.auth", "true");
props.put("mail.smtp.port", "465");
props.put("mail.smtp.ssl.checkserveridentity", true); // Compliant
Session session = Session.getDefaultInstance(props, new javax.mail.Authenticator() {
  protected PasswordAuthentication getPasswordAuthentication() {
    return new PasswordAuthentication("username@gmail.com", "password");
  }
});
```

## 26.不应使用弱 SSL/TLS 协议

当使用或允许不安全的 TLS 协议版本（即不同于“TLSv1.2”、“TLSv1.3”、“DTLSv1.2”或“DTLSv1.3”的协议）时，此规则会引发问题。

建议强制使用 TLS 1.2 作为最低协议版本，并禁用 TLS 1.0 等旧版本。如果不这样做，可能会为降级攻击打开大门：能够拦截连接的恶意行为者可以修改请求的协议版本并将其降级为安全性较低的版本。

在大多数情况下，使用默认系统配置不符合要求。事实上，应用程序可能会部署在具有不同配置的各种系统上。虽然在现代最新系统上使用系统默认值可能是安全的，但在较旧的系统上可能并非如此。因此，建议在每种情况下都明确设置安全配置。

Weak SSL/TLS protocols should not be used

不合规代码示例

`javax.net.ssl.SSLContext` library:

```
context = SSLContext.getInstance("TLSv1.1"); // Noncompliant
```

[okhttp](https://square.github.io/okhttp/) library:

```
ConnectionSpec spec = new ConnectionSpec.Builder(ConnectionSpec.MODERN_TLS)
      .tlsVersions(TlsVersion.TLS_1_1) // Noncompliant
      .build();
```

合规解决方案

`javax.net.ssl.SSLContext` library:

```
context = SSLContext.getInstance("TLSv1.2"); // Compliant
```

[okhttp](https://square.github.io/okhttp/) library:

```
ConnectionSpec spec = new ConnectionSpec.Builder(ConnectionSpec.MODERN_TLS)
      .tlsVersions(TlsVersion.TLS_1_2) // Compliant
      .build();
```

## 27.XML 解析器不应允许包含任意文件

XML 标准允许使用[xinclude](https://www.w3.org/TR/xinclude-11/)元素包含 xml 文件。

XML 处理器将用 href 属性中定义的 URI 处的文件内容替换 xinclude 元素，该文件可能来自文件系统或网络等外部存储，如果不采取任何限制措施，这可能会导致任意文件泄露或[服务器端请求伪造（SSRF）](https://owasp.org/www-community/attacks/Server_Side_Request_Forgery)漏洞。

XML parsers should not allow inclusion of arbitrary files

不合规代码示例

For [DocumentBuilder](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/DocumentBuilderFactory.html), [SAXParser](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/SAXParserFactory.html), [XMLInput](https://docs.oracle.com/javase/9/docs/api/javax/xml/stream/XMLInputFactory.html), [Transformer](https://docs.oracle.com/javase/9/docs/api/javax/xml/transform/TransformerFactory.html) and [Schema](https://docs.oracle.com/javase/9/docs/api/javax/xml/validation/SchemaFactory.html) JAPX factories:

```
factory.setXIncludeAware(true); // Noncompliant
// or
factory.setFeature("http://apache.org/xml/features/xinclude", true); // Noncompliant
```

For [Dom4j](https://dom4j.github.io/) library:

```
SAXReader xmlReader = new SAXReader();
xmlReader.setFeature("http://apache.org/xml/features/xinclude", true); // Noncompliant
```

For [Jdom2](http://www.jdom.org/) library:

```
SAXBuilder builder = new SAXBuilder();
builder.setFeature("http://apache.org/xml/features/xinclude", true); // Noncompliant
```

合规解决方案

Xinclude is disabled by default and can be explicitely disabled like below.

For [DocumentBuilder](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/DocumentBuilderFactory.html), [SAXParser](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/SAXParserFactory.html), [XMLInput](https://docs.oracle.com/javase/9/docs/api/javax/xml/stream/XMLInputFactory.html), [Transformer](https://docs.oracle.com/javase/9/docs/api/javax/xml/transform/TransformerFactory.html) and [Schema](https://docs.oracle.com/javase/9/docs/api/javax/xml/validation/SchemaFactory.html) JAPX factories:

```
factory.setXIncludeAware(false);
// or
factory.setFeature("http://apache.org/xml/features/xinclude", false);
```

For [Dom4j](https://dom4j.github.io/) library:

```
SAXReader xmlReader = new SAXReader();
xmlReader.setFeature("http://apache.org/xml/features/xinclude", false);
```

For [Jdom2](http://www.jdom.org/) library:

```
SAXBuilder builder = new SAXBuilder();
builder.setFeature("http://apache.org/xml/features/xinclude", false);
```

例外

This rule does not raise issues when Xinclude is enabled with a custom `EntityResolver`:

For DocumentBuilderFactory:

```
DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
factory.setXIncludeAware(true);
// ...
DocumentBuilder builder = factory.newDocumentBuilder();
builder.setEntityResolver((publicId, systemId) -> new MySafeEntityResolver(publicId, systemId));
```

For SAXBuilder:

```
SAXBuilder builder = new SAXBuilder();
builder.setFeature("http://apache.org/xml/features/xinclude", true);
builder.setEntityResolver((publicId, systemId) -> new MySafeEntityResolver(publicId, systemId));
```

For SAXReader:

```
SAXReader xmlReader = new SAXReader();
xmlReader.setFeature("http://apache.org/xml/features/xinclude", true);
xmlReader.setEntityResolver((publicId, systemId) -> new MySafeEntityResolver(publicId, systemId));
```

For XMLInputFactory:

```
XMLInputFactory factory = XMLInputFactory.newInstance();
factory.setProperty("http://apache.org/xml/features/xinclude", true);
factory.setXMLResolver(new MySafeEntityResolver());
```

## 28.XML 解析器不应该容易受到拒绝服务攻击

XML parsers should not be vulnerable to Denial of Service attacks

XML bomb / [billion laughs](https://en.wikipedia.org/wiki/Billion_laughs_attack) 攻击是一种恶意 XML 文档，其中包含重复出现的相同大型实体。如果没有限制（例如实体扩展的数量），XML 处理器在解析此类文档时会消耗大量内存和时间，从而导致拒绝服务。

不合规代码示例

For [DocumentBuilder](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/DocumentBuilderFactory.html), [SAXParser](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/SAXParserFactory.html) and [Schema](https://docs.oracle.com/javase/9/docs/api/javax/xml/validation/SchemaFactory.html) and [Transformer](https://docs.oracle.com/javase/9/docs/api/javax/xml/transform/TransformerFactory.html) JAPX factories:

```
DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, false); // Noncompliant

SAXParserFactory factory = SAXParserFactory.newInstance();
factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, false); // Noncompliant

SchemaFactory factory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, false); // Noncompliant

TransformerFactory factory = javax.xml.transform.TransformerFactory.newInstance();
factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, false); // Noncompliant
```

For [Dom4j](https://dom4j.github.io/) library:

```
SAXReader xmlReader = new SAXReader();
xmlReader.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, false); // Noncompliant
```

For [Jdom2](http://www.jdom.org/) library:

```
SAXBuilder builder = new SAXBuilder();
builder.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, false);  // Noncompliant
```

合规解决方案

For [DocumentBuilder](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/DocumentBuilderFactory.html), [SAXParser](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/SAXParserFactory.html) and [Schema](https://docs.oracle.com/javase/9/docs/api/javax/xml/validation/SchemaFactory.html) and [Transformer](https://docs.oracle.com/javase/9/docs/api/javax/xml/transform/TransformerFactory.html) JAPX factories:

```
DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);

SAXParserFactory factory = SAXParserFactory.newInstance();
factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);

SchemaFactory factory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);

TransformerFactory factory = javax.xml.transform.TransformerFactory.newInstance();
factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
```

For [Dom4j](https://dom4j.github.io/) library:

```
SAXReader xmlReader = new SAXReader();
xmlReader.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
```

For [Jdom2](http://www.jdom.org/) library:

```
SAXBuilder builder = new SAXBuilder();
builder.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
```

## 29.XML 解析器不应该容易受到 XXE 攻击

XML parsers should not be vulnerable to XXE attacks

XML 标准允许使用在文档的 DOCTYPE 中声明的实体，这些实体可以是[内部的](https://www.w3.org/TR/xml/#sec-internal-ent)，也可以是[外部的](https://www.w3.org/TR/xml/#sec-external-ent)。

在解析XML文件时，会从文件系统或网络等外部存储中检索外部实体的内容，如果不采取任何限制措施，这可能会导致任意文件泄露或[服务器端请求伪造（SSRF）](https://owasp.org/www-community/attacks/Server_Side_Request_Forgery)漏洞。

建议使用以下解决方案之一来限制外部实体的解析：

- 如果 DOCTYPE 没有必要，则完全禁用所有 DOCTYPE 声明。
- 如果不需要外部实体，则完全禁用其声明。
- 如果需要外部实体，则：
  - 如果可用，使用 XML 处理器功能仅授权所需的协议（例如：https）。
  - 并使用实体解析器（以及可选的 XML 目录）来仅解析受信任的实体。==不合规代码示例

对于[DocumentBuilder](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/DocumentBuilderFactory.html)、[SAXParser](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/SAXParserFactory.html)、[XMLInput](https://docs.oracle.com/javase/9/docs/api/javax/xml/stream/XMLInputFactory.html)、[Transformer](https://docs.oracle.com/javase/9/docs/api/javax/xml/transform/TransformerFactory.html)和[Schema](https://docs.oracle.com/javase/9/docs/api/javax/xml/validation/SchemaFactory.html) JAPX 工厂：

```
DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance(); // 不合规

SAXParserFactory factory = SAXParserFactory.newInstance(); // 不合规

XMLInputFactory factory = XMLInputFactory.newInstance(); // 不合规

TransformerFactory factory = javax.xml.transform.TransformerFactory.newInstance(); // 不合规

SchemaFactory factory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI); // 不合规
```

对于[Dom4j](https://dom4j.github.io/)库：

```
SAXReader xmlReader = new SAXReader(); // 不合规
```

对于[Jdom2](http://www.jdom.org/)库：

```
SAXBuilder builder = new SAXBuilder(); // 不合规
```

合规解决方案

For [DocumentBuilder](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/DocumentBuilderFactory.html), [SAXParser](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/SAXParserFactory.html), [XMLInput](https://docs.oracle.com/javase/9/docs/api/javax/xml/stream/XMLInputFactory.html), [Transformer](https://docs.oracle.com/javase/9/docs/api/javax/xml/transform/TransformerFactory.html) and [Schema](https://docs.oracle.com/javase/9/docs/api/javax/xml/validation/SchemaFactory.html) JAPX factories:

```
DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
// to be compliant, completely disable DOCTYPE declaration:
factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
// or completely disable external entities declarations:
factory.setFeature("http://xml.org/sax/features/external-general-entities", false);
factory.setFeature("http://xml.org/sax/features/external-parameter-entities", false);
// or prohibit the use of all protocols by external entities:
factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "");
factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
// or disable entity expansion but keep in mind that this doesn't prevent fetching external entities
// and this solution is not correct for OpenJDK < 13 due to a bug: https://bugs.openjdk.java.net/browse/JDK-8206132
factory.setExpandEntityReferences(false);


SAXParserFactory factory = SAXParserFactory.newInstance();
// to be compliant, completely disable DOCTYPE declaration:
factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
// or completely disable external entities declarations:
factory.setFeature("http://xml.org/sax/features/external-general-entities", false);
factory.setFeature("http://xml.org/sax/features/external-parameter-entities", false);
// or prohibit the use of all protocols by external entities:
SAXParser parser = factory.newSAXParser(); // Noncompliant
parser.setProperty(XMLConstants.ACCESS_EXTERNAL_DTD, "");
parser.setProperty(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");

XMLInputFactory factory = XMLInputFactory.newInstance();
// to be compliant, completely disable DOCTYPE declaration:
factory.setProperty(XMLInputFactory.SUPPORT_DTD, false);
// or completely disable external entities declarations:
factory.setProperty(XMLInputFactory.IS_SUPPORTING_EXTERNAL_ENTITIES, Boolean.FALSE);
// or prohibit the use of all protocols by external entities:
factory.setProperty(XMLConstants.ACCESS_EXTERNAL_DTD, "");
factory.setProperty(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");

TransformerFactory factory = javax.xml.transform.TransformerFactory.newInstance();
// to be compliant, prohibit the use of all protocols by external entities:
factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "");
factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_STYLESHEET, "");

SchemaFactory factory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
// to be compliant, completely disable DOCTYPE declaration:
factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
// or prohibit the use of all protocols by external entities:
factory.setProperty(XMLConstants.ACCESS_EXTERNAL_DTD, "");
factory.setProperty(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
```

For [Dom4j](https://dom4j.github.io/) library:

```
SAXReader xmlReader = new SAXReader();
xmlReader.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
```

For [Jdom2](http://www.jdom.org/) library:

```
SAXBuilder builder = new SAXBuilder();
builder.setProperty(XMLConstants.ACCESS_EXTERNAL_DTD, "");
builder.setProperty(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
```

## 30.XML 解析器不应加载外部架构

XML parsers should not load external schemas

默认情况下，XML 处理器会尝试加载所有 XML 模式和 DTD（它们的位置由`xsi:schemaLocation`属性和 `DOCTYPE`声明定义），可能来自外部存储（如文件系统或网络），如果不采取任何限制，这可能会导致[服务器端请求伪造（SSRF）](https://owasp.org/www-community/attacks/Server_Side_Request_Forgery)漏洞。

不合规代码示例

For [DocumentBuilder](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/DocumentBuilderFactory.html), [SAXParser](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/SAXParserFactory.html) and [Schema](https://docs.oracle.com/javase/9/docs/api/javax/xml/validation/SchemaFactory.html) JAPX factories:

```
DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
factory.setValidating(true); // Noncompliant
factory.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", true); // Noncompliant

SAXParserFactory factory = SAXParserFactory.newInstance();
factory.setValidating(true); // Noncompliant
factory.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", true); // Noncompliant

SchemaFactory schemaFactory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
schemaFactory.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", true); // Noncompliant
```

For [Dom4j](https://dom4j.github.io/) library:

```
SAXReader xmlReader = new SAXReader(); // Noncompliant
xmlReader.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", true);  // Noncompliant
```

For [Jdom2](http://www.jdom.org/) library:

```
SAXBuilder builder = new SAXBuilder();
builder.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", true); // Noncompliant
```

合规解决方案

For [DocumentBuilder](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/DocumentBuilderFactory.html), [SAXParser](https://docs.oracle.com/javase/9/docs/api/javax/xml/parsers/SAXParserFactory.html) and [Schema](https://docs.oracle.com/javase/9/docs/api/javax/xml/validation/SchemaFactory.html) JAPX factories:

```
DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
factory.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", false);

SAXParserFactory factory = SAXParserFactory.newInstance();
factory.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", false);

SchemaFactory schemaFactory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
schemaFactory.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", false);
```

For [Dom4j](https://dom4j.github.io/) library:

```
SAXReader xmlReader = new SAXReader(); // Noncompliant
xmlReader.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", false);
```

For [Jdom2](http://www.jdom.org/) library:

```
SAXBuilder builder = new SAXBuilder();
builder.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", false);
```

例外

This rules does not raise an issue when an `EntityResolver` is set.

```
DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
factory.setValidating(true);
DocumentBuilder builder = factory.newDocumentBuilder();
builder.setEntityResolver(new MyEntityResolver());

SAXBuilder builder = new SAXBuilder();
builder.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", true);
builder.setEntityResolver(new EntityResolver());
```

## 31.XML 签名应得到安全验证

XML signatures should be validated securely

XML 签名验证通过解析第三方数据来进行，这些数据只有在经过实际验证后才可信。

与任何其他解析过程一样，不受限制地验证第三方 XML 签名可能会导致安全漏洞。在这种情况下，威胁范围从拒绝服务到机密性泄露。

默认情况下，Java XML 数字签名 API 不会对 XML 签名验证施加限制，除非应用程序与安全管理器一起运行。
要保护应用程序免受这些漏洞的影响，请使用方法将`org.jcp.xml.dsig.secureValidation`属性设置为 。此属性可确保代码强制执行以下限制：`true``javax.xml.crypto.dsig.dom.DOMValidateContext.setProperty`

- 禁止使用 XSLT 转换
- `SignedInfo`将or元素的数量限制`Manifest Reference`为 30 个或更少
- 将变换次数限制`Reference`为 5 次或更少
- 禁止使用MD5相关签名或MAC算法
- 确保`Reference`ID 的唯一性，以帮助防止签名包装攻击
- 禁止引用 、 或 类型`http`的`https`URI`file`
- 不允许`RetrievalMethod`元素引用另一个`RetrievalMethod`元素
- 禁止少于 1024 位的 RSA 或 DSA 密钥

不合规代码示例

```
NodeList signatureElement = doc.getElementsByTagNameNS(XMLSignature.XMLNS, "Signature");

XMLSignatureFactory fac = XMLSignatureFactory.getInstance("DOM");
DOMValidateContext valContext = new DOMValidateContext(new KeyValueKeySelector(), signatureElement.item(0)); // Noncompliant
XMLSignature signature = fac.unmarshalXMLSignature(valContext);

boolean signatureValidity = signature.validate(valContext);
```

合规解决方案

In order to benefit from this secure validation mode, set the DOMValidateContext’s `org.jcp.xml.dsig.secureValidation` property to `TRUE`.

```
NodeList signatureElement = doc.getElementsByTagNameNS(XMLSignature.XMLNS, "Signature");

XMLSignatureFactory fac = XMLSignatureFactory.getInstance("DOM");
DOMValidateContext valContext = new DOMValidateContext(new KeyValueKeySelector(), signatureElement.item(0));
valContext.setProperty("org.jcp.xml.dsig.secureValidation", Boolean.TRUE);
XMLSignature signature = fac.unmarshalXMLSignature(valContext);

boolean signatureValidity = signature.validate(valContext);
```