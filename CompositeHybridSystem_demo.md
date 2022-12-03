<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Creating and Simulating Multiple Interlinked Hybrid Systems
   </h1>
   <!--introduction-->
   <p>
    In this document, we demonstrate how to simulate multiple interlinked hybrid systems using the
    <a href="matlab:doc('CompositeHybridSystem')">
     <tt>
      CompositeHybridSystem
     </tt>
    </a>
    class.
   </p>
   <!--/introduction-->
   <h2>
    Contents
   </h2>
   <div>
    <ul>
     <li>
      <a href="#1">
       Mathematical Formulation
      </a>
     </li>
     <li>
      <a href="#2">
       Outline of How To Create a Composite System
      </a>
     </li>
     <li>
      <a href="#3">
       Creating Subsystems
      </a>
     </li>
     <li>
      <a href="#6">
       Output Functions
      </a>
     </li>
     <li>
      <a href="#7">
       Defining HybridSubsystems In-Line
      </a>
     </li>
     <li>
      <a href="#9">
       Creating a Compositite Hybrid System from Multiple Subsystems
      </a>
     </li>
     <li>
      <a href="#13">
       Subsystem Identifiers
      </a>
     </li>
     <li>
      <a href="#14">
       Input Functions
      </a>
     </li>
     <li>
      <a href="#17">
       Computing Solutions
      </a>
     </li>
     <li>
      <a href="#19">
       Plotting Solutions
      </a>
     </li>
     <li>
      <a href="#20">
       Subsystem Solutions
      </a>
     </li>
     <li>
      <a href="#25">
       Plotting Input and Output Signals
      </a>
     </li>
     <li>
      <a href="#26">
       Example: Single Subsystem
      </a>
     </li>
    </ul>
   </div>
   <h2 id="1">
    Mathematical Formulation
   </h2>
   <p>
    Consider the controlled hybrid systems
    <img alt="$\mathcal H_1$" src="CompositeHybridSystem_demo_eq08850866369030943493.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal H_2$" src="CompositeHybridSystem_demo_eq17345953345412758164.png" style="width:18px;height:13px;"/>
    with data
    <img alt="$(f_1, g_1, C_1, D_1)$" src="CompositeHybridSystem_demo_eq11422272616407182306.png" style="width:89px;height:15px;"/>
    and
    <img alt="$(f_2, g_2, C_2, D_2)$" src="CompositeHybridSystem_demo_eq15984287157275084275.png" style="width:89px;height:15px;"/>
    and state spaces
    <img alt="$\mathcal X_1$" src="CompositeHybridSystem_demo_eq01164184668950584742.png" style="width:14px;height:13px;"/>
    and
    <img alt="$\mathcal X_2.$" src="CompositeHybridSystem_demo_eq11285931500852445904.png" style="width:19px;height:13px;"/>
    Let
    <img alt="$x_1 \in \mathcal X_1$" src="CompositeHybridSystem_demo_eq00366550372947973915.png" style="width:47px;height:13px;"/>
    and
    <img alt="$x_2 \in \mathcal X_2.$" src="CompositeHybridSystem_demo_eq03229265331935422905.png" style="width:52px;height:13px;"/>
    The dynamics of
    <img alt="$\mathcal H_1$" src="CompositeHybridSystem_demo_eq08850866369030943493.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal H_2$" src="CompositeHybridSystem_demo_eq17345953345412758164.png" style="width:18px;height:13px;"/>
    are
   </p>
   <p>
    <img alt="$$ \left\{\begin{array}{ll}
   \dot{x}_1 = f_1(x_1, u_{C1}, t, j_1) &amp;(x_1, u_{C1}, t, j_1) \in C_1 \\
   x_1^+ = g_1(x_1, u_{D1}, t, j_1) &amp;(x_1, u_{D1}, t, j_1) \in D_1
\end{array} \right. \quad $$ and
$$ \quad \left\{\begin{array}{ll}
   \dot{x}_2 = f_2(x_2, u_{C2}, t, j_2) &amp;(x_2, u_{C2}, t, j_2) \in C_2 \\
   x_2^+ = g_2(x_2, u_{D2}, t, j_2) &amp;(x_2, u_{D2}, t, j_2) \in D_2.
\end{array}. \right. $$" src="CompositeHybridSystem_demo_eq15091468744987222659.png" style="width:664px;height:36px;"/>
   </p>
   <p>
    Each subsystem also has output values
   </p>
   <p>
    <img alt="$$ \left\{\begin{array}{l}
   y_{C1} = h_{C1}(x_1, u_{C1}, t, j_1) \\
   y_{D1} = h_{D1}(x_1, u_{D1}, t, j_1)
\end{array} \right. \quad $$ and $$ \quad
 \left\{\begin{array}{l}
   y_{C2} = h_{C1}(x_2, u_{C2}, t, j_2)  \\
   y_{D2} = h_{D2}(x_2, u_{D2}, t, j_2) .
\end{array} \right. $$" src="CompositeHybridSystem_demo_eq12236534586753419326.png" style="width:410px;height:36px;"/>
   </p>
   <p>
    Note that
    <img alt="$\mathcal H_1$" src="CompositeHybridSystem_demo_eq08850866369030943493.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal H_2$" src="CompositeHybridSystem_demo_eq17345953345412758164.png" style="width:18px;height:13px;"/>
    use the same continuous time
    <img alt="$t$" src="CompositeHybridSystem_demo_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    but different discrete times
    <img alt="$j_1$" src="CompositeHybridSystem_demo_eq11027772336683391126.png" style="width:10px;height:14px;"/>
    and
    <img alt="$j_2$" src="CompositeHybridSystem_demo_eq10188813646118110527.png" style="width:11px;height:14px;"/>
    because they jump independently of each other.
   </p>
   <p>
    To create feedback connections between
    <img alt="$\mathcal H_1$" src="CompositeHybridSystem_demo_eq08850866369030943493.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal H_2,$" src="CompositeHybridSystem_demo_eq09714297751090636819.png" style="width:22px;height:14px;"/>
    we choose the inputs
   </p>
   <p>
    <img alt="$$ \left\{\begin{array}{l}
  u_{C1} = \kappa_{1C}(y_{C1}, y_{C2}, t, j_1) \\
  u_{D1} = \kappa_{1D}(y_{D1}, y_{D2}, t, j_1)\end{array}\right.\quad $$ and
$$ \quad \left\{\begin{array}{l}
  u_{C2} = \kappa_{2C}(y_{C1}, y_{C2}, t, j_2) \\
  u_{D2} = \kappa_{2D}(y_{D1}, y_{D2}, t, j_2)\end{array}.\right.$$" src="CompositeHybridSystem_demo_eq18350766778839569292.png" style="width:433px;height:36px;"/>
   </p>
   <p>
    We define the system
    <img alt="$\tilde H$" src="CompositeHybridSystem_demo_eq01879709563122643720.png" style="width:13px;height:14px;"/>
    as the composition of subsystems
    <img alt="$\mathcal H_1$" src="CompositeHybridSystem_demo_eq08850866369030943493.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal H_2.$" src="CompositeHybridSystem_demo_eq09902766696422051011.png" style="width:22px;height:13px;"/>
    The state
    <img alt="$\tilde x$" src="CompositeHybridSystem_demo_eq15630970586153144333.png" style="width:8px;height:10px;"/>
    of
    <img alt="$\tilde H$" src="CompositeHybridSystem_demo_eq01879709563122643720.png" style="width:13px;height:14px;"/>
    is the concatenation of
    <img alt="$x_1$" src="CompositeHybridSystem_demo_eq15101748249292083964.png" style="width:13px;height:9px;"/>
    and
    <img alt="$x_2$" src="CompositeHybridSystem_demo_eq06755002702476203006.png" style="width:13px;height:9px;"/>
    along with
    <img alt="$j_1, j_2\in N$" src="CompositeHybridSystem_demo_eq00025579193765356515.png" style="width:62px;height:14px;"/>
    that track the discrete times of the subsystems (since they can jump at different times). That is,
    <img alt="$\tilde x = (x_1, x_2, j_1, j_2).$" src="CompositeHybridSystem_demo_eq08143250618024972596.png" style="width:114px;height:15px;"/>
    The system will flow when both subsystems are in their respective flow sets and to jump whenever either is in their jump set. Thus, we use the flow set
    <img alt="$\tilde C := C_1 \times C_2,$" src="CompositeHybridSystem_demo_eq11578791531056926493.png" style="width:89px;height:17px;"/>
    and the jump set
    <img alt="$\tilde D = (D_1 \times \mathcal X_2) \bigcup (\mathcal X_1 \times D_2).$" src="CompositeHybridSystem_demo_eq16648396346647310880.png" style="width:178px;height:18px;"/>
    In simulations, priority is given to jumps when
    <img alt="$x$" src="CompositeHybridSystem_demo_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    in the intesection of
    <img alt="$C$" src="CompositeHybridSystem_demo_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    and
    <img alt="$D$" src="CompositeHybridSystem_demo_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    . The flow map is
   </p>
   <p>
    <img alt="$$ \dot{\tilde{x}} = \tilde{f}(\tilde x):= \left[\begin{array}{c}
      f_1(x_1, u_{1C}, t, j_1) \\
      f_2(x_2, _{2C}, t, j_2) \\
      0 \\
      0 \end{array}\right].$$" src="CompositeHybridSystem_demo_eq05518698054412584854.png" style="width:218px;height:71px;"/>
   </p>
   <p>
    The jump map depends on whether
    <img alt="$\tilde x$" src="CompositeHybridSystem_demo_eq15630970586153144333.png" style="width:8px;height:10px;"/>
    is in
    <img alt="$D_1\times \mathcal X_2$" src="CompositeHybridSystem_demo_eq16782903949625800905.png" style="width:51px;height:13px;"/>
    or
    <img alt="$\mathcal X_1 \times D_2$" src="CompositeHybridSystem_demo_eq01627909796381605410.png" style="width:51px;height:13px;"/>
    . If
    <img alt="$\tilde x \in D_1\times \mathcal X_2,$" src="CompositeHybridSystem_demo_eq17062807375440727606.png" style="width:82px;height:14px;"/>
    then
   </p>
   <p>
    <img alt="$$\tilde x^+ = \tilde{g}_1(\tilde x):= \left[\begin{array}{c}
      g_1(x_1, u_{1D}, t, j_1) \\
      x_2 \\
      j_1 + 1 \\
      j_2 \end{array}\right],$$" src="CompositeHybridSystem_demo_eq02423307098297218951.png" style="width:231px;height:71px;"/>
   </p>
   <p>
    if
    <img alt="$\tilde x \in \mathcal X_1 \times D_2,$" src="CompositeHybridSystem_demo_eq04954548889891951850.png" style="width:82px;height:14px;"/>
    then
   </p>
   <p>
    <img alt="$$\tilde x^+ = \tilde{g}_2(\tilde x):= \left[\begin{array}{c}
      x_1 \\
      g_2(x_2, u_{2D}, t, j_2) \\
      j_1 \\
      j_2 + 1 \end{array}\right],$$" src="CompositeHybridSystem_demo_eq02166612184183800394.png" style="width:231px;height:71px;"/>
   </p>
   <p>
    and if
    <img alt="$\tilde x \in D_1 \times D_2,$" src="CompositeHybridSystem_demo_eq12367938646746054728.png" style="width:83px;height:14px;"/>
    then
   </p>
   <p>
    <img alt="$$\tilde x^+ = \tilde{g}_2(\tilde x):= \left[\begin{array}{c}
      g_1(x_1, u_{1D}, t, j_1) \\
      g_2(x_2, u_{2D}, t, j_2) \\
      j_1 + 1\\
      j_2 + 1 \end{array}\right].$$" src="CompositeHybridSystem_demo_eq00513400047599751574.png" style="width:231px;height:71px;"/>
   </p>
   <h2 id="2">
    Outline of How To Create a Composite System
   </h2>
   <p>
    To implement a composite hyrbid system, we use the
    <tt>
     CompositeHybridSystem
    </tt>
    and
    <tt>
     HybridSubsytem
    </tt>
    classes. Each
    <tt>
     CompositeHybridSystem
    </tt>
    contains one or more
    <tt>
     HybridSubsystem
    </tt>
    objects. The following diagram shows the relationship between classes. An open arrowhead indicates a subclass/superclass relationship. (Note that
    <tt>
     HybridSubsystem
    </tt>
    is not a subclass of
    <tt>
     HybridSystem
    </tt>
    .)
   </p>
   <p>
    <img alt="" hspace="5" src="images/system_hierarchy.svg" vspace="5"/>
   </p>
   <p>
    Implementing a composite system consists of three steps:
   </p>
   <div>
    <ol>
     <li>
      Create one or more
      <tt>
       HybridSubsystem
      </tt>
      objects, either by writing custom subclasses or using existing classes (such as those in
      <tt>
       hybrid.subsystems
      </tt>
      ).
     </li>
     <li>
      Create a
      <tt>
       CompositeHybridSystem
      </tt>
      from the collection of
      <tt>
       HybridSubsystem
      </tt>
      objets.
     </li>
     <li>
      Define input functions for each subsystem.
     </li>
    </ol>
   </div>
   <p>
    A solution to a
    <tt>
     CompositeHybridSystem
    </tt>
    can be computed and plotted just like any other
    <tt>
     HybridSystem
    </tt>
    object. Information about subsystem state, input, and output values are also provided.
   </p>
   <h2 id="3">
    Creating Subsystems
   </h2>
   <p>
    In the Hybrid Equations Toolbox, hybrid subsystems, such as
    <img alt="$\mathcal{H}_1$" src="CompositeHybridSystem_demo_eq10915717774803591671.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal{H}_2$" src="CompositeHybridSystem_demo_eq00739713502411442416.png" style="width:18px;height:13px;"/>
    above, are represented by the
    <tt>
     HybridSubsystem
    </tt>
    class.
    <tt>
     HybridSubsystem
    </tt>
    is an abstract class, which means that some of its methods are not fully defined, so a
    <tt>
     HybridSubsystem
    </tt>
    object cannot be created directly. Instead, it is necessary to implement a subclass of
    <tt>
     HybridSubsystem
    </tt>
    (or use an existing subclass) that provides the full definitions of the abstract methods in
    <tt>
     HybridSubsystem
    </tt>
    . In this tutorial, we use several
    <tt>
     HybridSubsystem
    </tt>
    subclasses located in the
    <tt>
     hybrid.subsystems
    </tt>
    package.
   </p>
   <pre class="codeinput">help <span class="string">hybrid.subsystems</span>
</pre>
   <pre class="codeoutput">Contents of hybrid.subsystems package:

      ContinuousSubsystem - Hybrid subsystems that do not have discrete dynamics.
LinearContinuousSubsystem - Hybrid subsystems that have linear continuous dynamics and no discrete dynamics.
      MemorylessSubsystem - Hybrid subsystems with output that is generated solely from the input (no state values).
          SwitchSubsystem - Hybrid subsystems for switching the output between two input values. (EXPERIMENTAL)
            ZeroOrderHold - Hybrid subsystems that periodically sample the input to generate a piecewise constant output.

</pre>
   <p>
    See
    [[here|MATLAB_packages]]
    for details regarding namespace packages.
   </p>
   <p>
    We will look at
    <a href="matlab:open('hybrid.examples.BouncingBallSubsystem')">
     <tt>
      hybrid.examples.BouncingBallSubsystem
     </tt>
    </a>
    as an example of how to implement a
    <tt>
     HybridSubsystem
    </tt>
    . A script for running this example is provided at
    <a href="matlab:open('hybrid.examples.run_bouncing_ball_with_input')">
     <tt>
      hybrid.examples.run_bouncing_ball_with_input
     </tt>
    </a>
    (the prefix
    <tt>
     hybrid.examples.
    </tt>
    indicates the
    [[package namespace|MATLAB_packages]]
    that contains
    <tt>
     BouncingBallSubsystem.m
    </tt>
    and
    <tt>
     run_bouncing_ball_with_input.m
    </tt>
    ). Mathematically, we write the hybrid subsystem as
   </p>
   <p>
    <img alt="$$ \mathcal{H}_{\mathrm{BB}}:\left\{\begin{array}{ll}
   \dot{x} = f_{\mathrm{BB}}(x) := \left[\matrix{x_2 \\ -\gamma}\right]
      &amp; x \in C_{\mathrm{BB}} := \{(x_1, x_2) \in R^2 \mid x_1 \geq 0 \textrm{ or } x_2 \geq 0\} \\
   x^+ = g_{\mathrm{BB}}(x, u_{D}) := \left[\matrix{x_1 \\ -\lambda x_2}\right]
                                      + \left[\matrix{0 \\ 1}\right]u_D
      &amp; x \in D_{\mathrm{BB}} := \{(x_1, x_2) \in R^2 \mid x_1 \leq 0, x_2 \leq 0\}
\end{array} \right.$$" src="CompositeHybridSystem_demo_eq06425935163702822408.png" style="width:611px;height:71px;"/>
   </p>
   <p>
    The bouncing ball subsystem is translated into MATLAB code as follows.
   </p>
   <pre class="language-matlab">
<span class="keyword">classdef</span> BouncingBallSubsystem &lt; HybridSubsystem
<span class="comment">% A bouncing ball with an input modeled as a HybridSubsystem subclass.</span>


    <span class="comment">% Define properties of the system that can be modified.</span>
    <span class="keyword">properties</span>
        gamma = -9.8; <span class="comment">% Acceleration due to gravity.</span>
        lambda = 0.9; <span class="comment">% Coefficient of bounce restitution.</span>
    <span class="keyword">end</span>

    <span class="comment">% Define properties of the system that cannot be modified (i.e., "immutable").</span>
    <span class="keyword">properties</span>(SetAccess = immutable)
        <span class="comment">% The index of the ball's height within the state vector.</span>
        height_index = 1;
        <span class="comment">% The index of the ball's velocity within the state vector.</span>
        velocity_index = 2;
    <span class="keyword">end</span>
    
    <span class="keyword">methods</span>
        <span class="keyword">function</span> obj = BouncingBallSubsystem() <span class="comment">% Constructor.</span>
            state_dim = 2;
            input_dim = 1;
            output_dim = 2; <span class="comment">% Matches state_dim (default).</span>
            output_fnc = @(x) x; <span class="comment">% Full-state output (default).</span>

            <span class="comment">% Call the constructor of the superclass 'HybridSubsystem' to create</span>
            <span class="comment">% the object.</span>
            obj = obj@HybridSubsystem(state_dim, input_dim, output_dim, output_fnc);
        <span class="keyword">end</span>

        <span class="comment">% To define the data (f, g, C, D) of the system, we implement </span>
        <span class="comment">% the abstract functions from HybridSubsystem.m</span>
        
        <span class="keyword">function</span> xdot = flowMap(this, x, u, t, j)  
            <span class="comment">% Extract the state component 'v'.</span>
            v = x(this.velocity_index);

            <span class="comment">% Define the value of f(x, u). </span>
            xdot = [v; this.gamma];
        <span class="keyword">end</span>

        <span class="keyword">function</span> xplus = jumpMap(this, x, u, t, j) 
            <span class="comment">% Extract the state components.</span>
            h = x(this.height_index);
            v = x(this.velocity_index);
            <span class="comment">% Define the value of g(x, u). </span>
            xplus = [h; -this.lambda*v + u];
        <span class="keyword">end</span> 

        <span class="keyword">function</span> inC = flowSetIndicator(this, x, u, t, j)
            <span class="comment">% Extract the state components.</span>
            h = x(this.height_index);
            v = x(this.velocity_index);

            <span class="comment">% Set 'inC' to 1 if 'x' is in the flow set and to 0 otherwise.</span>
            inC = h &gt;= 0 || v &gt;= 0;
        <span class="keyword">end</span> 

        <span class="keyword">function</span> inD = jumpSetIndicator(this, x, u, t, j)
            <span class="comment">% Extract the state components.</span>
            h = x(this.height_index);
            v = x(this.velocity_index);

            <span class="comment">% Set 'inD' to 1 if 'x' is in the jump set and to 0 otherwise.</span>
            inD = h &lt;= 0 &amp;&amp; v &lt;= 0;
        <span class="keyword">end</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <p>
    In the constructor for
    <tt>
     BouncingBallSubsystem
    </tt>
    , the state, input, and output dimensions and the output function are set by passing values to the superclass constructor
    <tt>
     obj@HybridSubsystem
    </tt>
    . The
    <tt>
     flowMap
    </tt>
    ,
    <tt>
     jumpMap
    </tt>
    ,
    <tt>
     flowSetIndicator
    </tt>
    , and
    <tt>
     jumpSetIndicator
    </tt>
    functions are defined similarly to the corresponding functions in
    <tt>
     HybridSystem
    </tt>
    classes with two exceptions:
   </p>
   <div>
    <ol>
     <li>
      The subsystem input
      <img alt="$u$" src="CompositeHybridSystem_demo_eq15012583454694319273.png" style="width:8px;height:7px;"/>
      is included as the second input argument for each functions.
     </li>
     <li>
      All four input arguments (i.e.,
      <tt>
       'x, u, t, j'
      </tt>
      ) must be included, even if they are unused. (Unused arguments can be replaced with
      <tt>
       '~'
      </tt>
      .)
     </li>
    </ol>
   </div>
   <h2 id="6">
    Output Functions
   </h2>
   <p>
    For each subsystem, the flow output function
    <img alt="$h_C$" src="CompositeHybridSystem_demo_eq07756079644949404582.png" style="width:16px;height:13px;"/>
    and a jump output function
    <img alt="$h_D$" src="CompositeHybridSystem_demo_eq03695818578162677535.png" style="width:16px;height:13px;"/>
    can be set by passing zero, one, or two function handles to the
    <tt>
     HybridSubsystem
    </tt>
    superclass constructor. If no output functions handles are given, explictly, then the output functions return the full subsystem state
    <img alt="$h_C(x) = h_D(x) = x$" src="CompositeHybridSystem_demo_eq05878354340157456445.png" style="width:122px;height:15px;"/>
    . If one function handle is given, then it defines output for both flows and jumps. If two functions are given, then the first defines flow output and the second defines jump output. Both functions must have the same size outputs, which match the output_dimension. The output function handle must have input arguments in one of the following forms:
    <tt>
     (x), (x, u), (x, u, t)
    </tt>
    , or
    <tt>
     (x, u, t, j)
    </tt>
    . In order for the solver to determine the order to evaluate input and outputs, the
    <tt>
     u
    </tt>
    input argument must be omitted or replaced with
    <tt>
     '~'
    </tt>
    if it is unused.
   </p>
   <h2 id="7">
    Defining HybridSubsystems In-Line
   </h2>
   <p>
    As an alternative to writing new
    <tt>
     HybridSubsystem
    </tt>
    subclasses, the
    <tt>
     HybridSubsystemBuilder
    </tt>
    class can be used to create
    <tt>
     HyrbidSubsystems
    </tt>
    in-line (see
    <tt>
     doc HybridSubsystemBuilder
    </tt>
    for details).
   </p>
   <pre class="codeinput">HybridSubsystemBuilder()<span class="keyword">...</span>
    .stateDimension(2)<span class="keyword">...</span>
    .inputDimension(1)<span class="keyword">...</span>
    .outputDimension(1)<span class="keyword">...</span>
    .flowMap(@(x, u) x + [1; 0]*u)<span class="keyword">...</span>
    .jumpMap(@(x) 0.5*x)<span class="keyword">...</span>
    .flowSetIndicator(@(x) norm(x) &lt;= 0)<span class="keyword">...</span>
    .jumpSetIndicator(@(x) norm(x) &gt;= 0)<span class="keyword">...</span>
    .flowOutput(@(x) x(1))<span class="keyword">...</span>
    .jumpOutput(@(x) x(2))<span class="keyword">...</span>
    .build();
</pre>
   <p>
    Creating subsytems with
    <tt>
     HybridSubsystemBuilder
    </tt>
    is not recommended except for prototypes or demonstrations (such as this tutorial) becuase it makes code execution slower and dubugging more difficult.
   </p>
   <h2 id="9">
    Creating a Compositite Hybrid System from Multiple Subsystems
   </h2>
   <p>
    In this example, two subsystems are created. The first is a bouncing ball with controlled impulses applied at each bounce.
   </p>
   <pre class="codeinput">ball_subsys = hybrid.examples.BouncingBallSubsystem();
</pre>
   <p>
    The second subsystem is a controller that decides the strength of each impluse with the goal of achieving periodic bouncing. The control strategy is very simple. At each bounce, the controller resets a timer. If the timer at the next bounce is less than the target period, then the strength of the impulse is increased, and if it is less, then the impulse is decreased. The state of the controller is
    <img alt="$(p, \tau)$" src="CompositeHybridSystem_demo_eq07012248438401982077.png" style="width:31px;height:15px;"/>
    where
    <img alt="$p$" src="CompositeHybridSystem_demo_eq03729901751903020778.png" style="width:8px;height:10px;"/>
    is the strength of the impulse that will be applied at the next jump and
    <img alt="$\tau$" src="CompositeHybridSystem_demo_eq00761495372935892241.png" style="width:8px;height:7px;"/>
    is the timer. Let
    <img alt="$T$" src="CompositeHybridSystem_demo_eq02773292069783016909.png" style="width:11px;height:10px;"/>
    be the desired period. Then, the dynamics of the controller are chosen to be
   </p>
   <p>
    <img alt="$$\left\{ \begin{array}{ll} \left[\matrix{ \dot p \\ \dot \tau } \right] =
\left[\matrix{0 \\ 1}\right] &amp; u \in C := \{0\} \\ \left[\matrix{p^+ \\ \tau^+ } \right] =
\left[\matrix{\max\{0, p + (T-\tau)\} \\ 0}\right] &amp; u \in D := \{1\} \end{array} \right. .$$" src="CompositeHybridSystem_demo_eq06880824197062799771.png" style="width:338px;height:71px;"/>
   </p>
   <pre class="codeinput">target_period = 2.0;

<span class="comment">% For clarity, we name the indices for each component in the state vector.</span>
p_ndx = 1;
tau_ndx = 2;

<span class="comment">% During flows, p is constant and tau increases at a constant rate.</span>
f = @(x) [0; 1]; <span class="comment">% pdot = 0, taudot = 1.</span>

<span class="comment">% At each jump, the controller updates the first component based on whether the</span>
<span class="comment">% timer was more or less than the target period.</span>
g = @(x, u) [max(0, x(p_ndx) + target_period-x(tau_ndx)); 0];

controller_subsys = HybridSubsystemBuilder()<span class="keyword">...</span>
                    .stateDimension(2)<span class="keyword">...</span><span class="comment"> % state: p and \tau</span>
                    .inputDimension(1)<span class="keyword">...</span><span class="comment"> % input: u=1 if ball should bounce and 0 otherwise.</span>
                    .outputDimension(1)<span class="keyword">...</span><span class="comment"> % output: impulse p</span>
                    .flowMap(f)<span class="keyword">...</span>
                    .jumpMap(g)<span class="keyword">...</span>
                    .flowSetIndicator(@(x) 1)<span class="keyword">...</span>
                    .jumpSetIndicator(@(~, u) u)<span class="keyword">...</span><span class="comment"> % 'u' will be 1 when the ball bounces.</span>
                    .output(@(x) x(p_ndx))<span class="keyword">...</span><span class="comment"> % Output 'p'</span>
                    .build();
</pre>
   <p>
    We can test that the data for the subsystems return values of the correct sizes and assert whether particular points are inside
    <img alt="$C$" src="CompositeHybridSystem_demo_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    or
    <img alt="$D$" src="CompositeHybridSystem_demo_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    .
   </p>
   <pre class="codeinput"> <span class="comment">% Evaluates functions at origin and checks output sizes.</span>
ball_subsys.checkFunctions();

<span class="comment">% Evaluate functions at x=[10;0] and check output sizes.</span>
ball_subsys.checkFunctions([10; 0]);

<span class="comment">% Above ground.</span>
ball_subsys.assertInC([1; 0]);
ball_subsys.assertNotInD([1; 0]);

<span class="comment">% At ground, stationary.</span>
ball_subsys.assertInC([0; 0]);
ball_subsys.assertInD([0; 0]);

<span class="comment">% Below ground, moving down.</span>
ball_subsys.assertNotInC([-1; -1]);
ball_subsys.assertInD([-1; -1]);
disp(<span class="string">'All checks passed.'</span>)
</pre>
   <pre class="codeoutput">All checks passed.
</pre>
   <p>
    Now that we have two subsystems, we pass these to the
    <tt>
     CompositeHybridSystem
    </tt>
    constructor to create a coupled system. There are two forms of the constructor arguments. The first is to simply pass the list of subsystems.
   </p>
   <pre class="language-matlab">sys = CompositeHybridSystem(bb_plant, bb_controller);
</pre>
   <p>
    Alternatively, names can be given to each subsystem by passing strings before each subsystem in the
    <tt>
     CompositeHybridSystem
    </tt>
    constructor. If any subsystems are named, then all the subsystems must be named.
   </p>
   <pre class="codeinput">sys_bb = CompositeHybridSystem(<span class="string">'Ball'</span>, ball_subsys, <span class="string">'Controller'</span>, controller_subsys)
</pre>
   <pre class="codeoutput">sys_bb = 
CompositeHybridSystem:
├ Subsystem 1: 'Ball' (hybrid.examples.BouncingBallSubsystem)
│ 		  Flow input: @(~,~,~)zeros(1,1)
│ 		  Jump input: @(~,~,~)zeros(1,1)
│ 		      Output: y1=@(x)x
│ 		 Dimensions: State=2, Input=1, Output=2
└ Subsystem 2: 'Controller' (hybrid.internal.EZHybridSubsystem)
  		  Flow input: @(~,~,~)zeros(1,1)
  		  Jump input: @(~,~,~)zeros(1,1)
  		      Output: y2=@(x)x(p_ndx)
  		 Dimensions: State=2, Input=1, Output=1
</pre>
   <h2 id="13">
    Subsystem Identifiers
   </h2>
   <p>
    For each subsystem, we define its
    <i>
     subsystem identifiers
    </i>
    as the following:
   </p>
   <div>
    <ol>
     <li>
      The positive integer matching the ordinal position of the subsystem in the
      <tt>
       CompositeHybridSystem
      </tt>
      constructor arguments.
     </li>
     <li>
      A refernce to the
      <tt>
       HybridSubsystem
      </tt>
      object itself (such as the variables
      <tt>
       ball_subsys
      </tt>
      and
      <tt>
       controller_subsys
      </tt>
      , above).
     </li>
     <li>
      The subsystem's name, if given in the constructor.
     </li>
    </ol>
   </div>
   <p>
    For example, for the system constructed above, the subsystem identifiers for each subsystem are:
   </p>
   <div>
    <ul>
     <li>
      <tt>
       1
      </tt>
      ,
      <tt>
       ball_subsys
      </tt>
      , and
      <tt>
       'Ball'
      </tt>
      .
     </li>
     <li>
      <tt>
       2
      </tt>
      ,
      <tt>
       controller_subsys
      </tt>
      , and
      <tt>
       'Controller'
      </tt>
      .
     </li>
    </ul>
   </div>
   <h2 id="14">
    Input Functions
   </h2>
   <p>
    Each subsystem has a
    <i>
     flow input function
    </i>
    and a
    <i>
     jump input function.
    </i>
    The flow input function determines the input values for the subsystem during each interval of flow and the jump input function determines the input at each jump. The functions
    <tt>
     setFlowInput
    </tt>
    , and
    <tt>
     setJumpInput
    </tt>
    set the respective input functions for a given subsystem and
    <tt>
     setInput
    </tt>
    sets both the flow input and the jump input to a single function. The first argument is a subsystem identifier, described above. The second argument is the input function, given as a function handle. The input function must have one of the following forms:
   </p>
   <div>
    <ul>
     <li>
      <tt>
       @()
      </tt>
     </li>
     <li>
      <tt>
       @(y1)
      </tt>
     </li>
     <li>
      <img alt="$\vdots$" src="CompositeHybridSystem_demo_eq06665707213272113710.png" style="width:2px;height:14px;"/>
     </li>
     <li>
      <tt>
       @(y1, y2, ..., yN)
      </tt>
     </li>
     <li>
      <tt>
       @(y1, y2, ..., yN, t)
      </tt>
     </li>
     <li>
      <tt>
       @(y1, y2, ..., yN, t, j)
      </tt>
      where '...' is replaced with the appropriate number of arguments.
     </li>
    </ul>
   </div>
   <pre class="language-matlab">sys.setJumpInput(1, @(y1, y2) y2);
sys.setInput(bb_controller, @(y1, y2) y2);
sys.setFlowInput(<span class="string">'Plant'</span>, @(y1, y2) y1(1)-y2(1));
</pre>
   <p>
    The input functions must have between zero and
    <img alt="$N+2$" src="CompositeHybridSystem_demo_eq01286328325159573206.png" style="width:38px;height:12px;"/>
    input arguments, where
    <img alt="$N$" src="CompositeHybridSystem_demo_eq05705075896852816573.png" style="width:13px;height:10px;"/>
    is the number of subsystems. The first
    <img alt="$N$" src="CompositeHybridSystem_demo_eq05705075896852816573.png" style="width:13px;height:10px;"/>
    arguments are passed the output values of each corresponding subsystem, and, if present, the
    <img alt="$N+1$" src="CompositeHybridSystem_demo_eq10771207345375056811.png" style="width:38px;height:12px;"/>
    argument is passed the continuous time
    <tt>
     t
    </tt>
    for the composite system (which equals the continuous time of the subsystems), and the
    <img alt="$N+2$" src="CompositeHybridSystem_demo_eq01286328325159573206.png" style="width:38px;height:12px;"/>
    argument is passed the discrete time
    <tt>
     j
    </tt>
    for that subsystem, which is
    <i>
     not
    </i>
    (in general) the same as the discrete time of the composite system.
   </p>
   <p>
    As with output functions, any unused input arguments (especially the inputs that recieve outputs from other systems, e.g.,
    <tt>
     y1
    </tt>
    ,
    <tt>
     y2
    </tt>
    , etc.) should be omitted or replaced with
    <tt>
     '~'
    </tt>
    so that the solver can determine which order to evaluate the input and output functions.
   </p>
   <p>
    For our example, we set the jump input for the ball such that the output of the controller is passed as the input to the ball.
   </p>
   <pre class="codeinput">sys_bb.setJumpInput(<span class="string">'Ball'</span>,  @( ~, y_controller) y_controller);
</pre>
   <p>
    The input for the controller is set such that the output of the ball's
    <tt>
     jumpSetIndicator
    </tt>
    is passed to the input of the controller. Thus, the input to the controller is 1 if the ball should jump and 0 otherwise. This allows the controller to know when the ball hits the ground.
   </p>
   <pre class="codeinput">controller_fcn = @(y_ball,  ~) ball_subsys.jumpSetIndicator(y_ball);
sys_bb.setInput(<span class="string">'Controller'</span>, controller_fcn);
</pre>
   <p>
    Calling
    <tt>
     sys_bb
    </tt>
    without a semicolon prints useful information for verifying that the inputs are wired correctly.
   </p>
   <pre class="codeinput">sys_bb
</pre>
   <pre class="codeoutput">sys_bb = 
CompositeHybridSystem:
├ Subsystem 1: 'Ball' (hybrid.examples.BouncingBallSubsystem)
│ 		  Flow input: @(~,~,~)zeros(1,1)
│ 		  Jump input: @(~,y_controller)y_controller
│ 		      Output: y1=@(x)x
│ 		 Dimensions: State=2, Input=1, Output=2
└ Subsystem 2: 'Controller' (hybrid.internal.EZHybridSubsystem)
  		       Input: @(y_ball,~)ball_subsys.jumpSetIndicator(y_ball)
  		      Output: y2=@(x)x(p_ndx)
  		 Dimensions: State=2, Input=1, Output=1
</pre>
   <h2 id="17">
    Computing Solutions
   </h2>
   <p>
    To compute a solution, we call
    <tt>
     solve
    </tt>
    on the system, similar to a standard
    <tt>
     HybridSystem
    </tt>
    except that the first argument is a cell array that contains the initial states of each subsystem (rather than passing the entire composite state
    <tt>
     [x_1; x_2; ... x_N, j_1, j_2, ..., j_N]
    </tt>
    ). Internally, the solve function handles the necessary concatenation of the states and appends the discrete time variables
    <tt>
     j1
    </tt>
    and
    <tt>
     j2
    </tt>
    .
   </p>
   <pre class="codeinput">x_ball_initial = [1;  0];
x_controller_initial = [0; 0];
x0_cell = {x_ball_initial; x_controller_initial};
tspan = [0, 60];
jspan = [0, 30];
sol_bb = sys_bb.solve(x0_cell, tspan, jspan)
</pre>
   <pre class="codeoutput">sol_bb = 
  CompositeHybridSolution with properties:

            subsys_count: 2
                      x0: [6×1 double]
                      xf: [6×1 double]
       termination_cause: T_REACHED_END_OF_TSPAN
                       t: [1064×1 double]
                       j: [1064×1 double]
                       x: [1064×6 double]
            flow_lengths: [28×1 double]
              jump_times: [27×1 double]
    shortest_flow_length: 0.2227
       total_flow_length: 60
              jump_count: 27
</pre>
   <p>
    The
    <tt>
     CompositeHybridSystem.solve
    </tt>
    function supports the optional arguments supported by
    <tt>
     HybridSystem.solve
    </tt>
    , such as an
    <tt>
     HybridSolverConfig
    </tt>
    object or
    <tt>
     'silent'
    </tt>
    . See
   </p>
   <pre class="language-matlab">doc <span class="string">HybridSystem.solve</span>
</pre>
   <p>
    and
   </p>
   <pre class="language-matlab">doc <span class="string">HybridSolverConfig.</span>
</pre>
   <h2 id="19">
    Plotting Solutions
   </h2>
   <p>
    Plotting
    <tt>
     sol
    </tt>
    , we see all of the states of the composite system.
   </p>
   <pre class="codeinput">hpb = HybridPlotBuilder().subplots(<span class="string">'on'</span>);
hpb.title(<span class="string">'Ball Subsystem'</span>)<span class="keyword">...</span>
    .labels(<span class="string">'$h$'</span>, <span class="string">'$v$'</span>)<span class="keyword">...</span>
    .plotFlows(sol_bb.select(1:2));
snapnow() <span class="comment">% Show current figure in document.</span>

hpb.title(<span class="string">'Controller Subsystem'</span>)<span class="keyword">...</span>
    .labels(<span class="string">'$u$'</span>, <span class="string">'$\tau$'</span>)<span class="keyword">...</span>
    .plotFlows(sol_bb.select(3:4));
snapnow() <span class="comment">% Show current figure in document.</span>

hpb.title(<span class="string">'Discrete Times'</span>)<span class="keyword">...</span>
    .labels(<span class="string">'$j_1$'</span>, <span class="string">'$j_2$'</span>)<span class="keyword">...</span>
    .plotFlows(sol_bb.select(5:6));
</pre>
   <img alt="" hspace="5" src="CompositeHybridSystem_demo_01.png" vspace="5"/>
   <img alt="" hspace="5" src="CompositeHybridSystem_demo_02.png" vspace="5"/>
   <img alt="" hspace="5" src="CompositeHybridSystem_demo_03.png" vspace="5"/>
   <h2 id="20">
    Subsystem Solutions
   </h2>
   <p>
    The
    <tt>
     solve
    </tt>
    function returns a
    <tt>
     CompositeHybridSolution
    </tt>
    object that contains all the same information as
    <tt>
     HybridSolution
    </tt>
    , but allows accessing the subsystem solutions individually (which include the state, inputs, and outputs for each subsystem). The solutions to subsystems can be accessed by placing a subsystem ID within parentheses immediately after
    <tt>
     sol
    </tt>
    .
   </p>
   <pre class="codeinput">sol_bb(1);
sol_bb(controller_subsys);
sol_bb(<span class="string">'Ball'</span>);
</pre>
   <p>
    <img alt="" hspace="5" src="images/solution_hierarchy.svg" vspace="5"/>
   </p>
   <p>
    Subsystem solutions have all the same properties as a
    <tt>
     HybridSolution
    </tt>
    , e.g.,
   </p>
   <pre class="codeinput">sol_bb(<span class="string">'Ball'</span>).termination_cause
</pre>
   <pre class="codeoutput">ans = 
  TerminationCause enumeration
    T_REACHED_END_OF_TSPAN
</pre>
   <p>
    as well as the input and output values, which are stored in the properties
    <tt>
     u
    </tt>
    and
    <tt>
     y
    </tt>
    , respectively.
   </p>
   <pre class="codeinput">size(sol_bb(<span class="string">'Ball'</span>).u)
size(sol_bb(<span class="string">'Ball'</span>).y)
</pre>
   <pre class="codeoutput">ans =
        1064           1
ans =
        1064           2
</pre>
   <p>
    The subsystem solutions can plotted just like any other
    <tt>
     HybridSolution
    </tt>
    .
   </p>
   <pre class="codeinput">clf
hpb = HybridPlotBuilder().subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .labels(<span class="string">'$h$'</span>, <span class="string">'$v$'</span>)<span class="keyword">...</span>
    .titles(<span class="string">'Height'</span>, <span class="string">'Velocity'</span>);
hpb.plotFlows(sol_bb(<span class="string">'Ball'</span>));
</pre>
   <img alt="" hspace="5" src="CompositeHybridSystem_demo_04.png" vspace="5"/>
   <h2 id="25">
    Plotting Input and Output Signals
   </h2>
   <p>
    The control signal for a subsystem can be plotted by passing the subsystem solution object and the control signal to the plotting functions in
    <tt>
     HybridPlotBuilder
    </tt>
    . If flow inputs and jump inputs are different functions, we recommend plotting flows and jumps separately. In our case, the jump input was not set, so the plot shows that the values are zero.
   </p>
   <pre class="codeinput">clf
<span class="comment">% Plot Input Signal</span>
subplot(2, 1, 1)
<span class="comment">% We reuse a single HybridPlotBuilder for both plots so they are both included in the legend.</span>
hpb = HybridPlotBuilder().title(<span class="string">'Input Signal'</span>).jumpColor(<span class="string">'none'</span>)<span class="keyword">...</span>
    .filter(~sol_bb.is_jump_start)<span class="keyword">...</span>
    .legend(<span class="string">'$u_{C}$'</span>)<span class="keyword">...</span>
    .plotFlows(sol_bb, sol_bb(<span class="string">'Ball'</span>).u);
hold <span class="string">on</span>
hpb.jumpMarker(<span class="string">'*'</span>).jumpColor(<span class="string">'r'</span>).flowColor(<span class="string">'none'</span>)<span class="keyword">...</span>
    .filter(sol_bb.is_jump_start)<span class="keyword">...</span>
    .legend({<span class="string">'$u_D$'</span>}, <span class="string">'location'</span>, <span class="string">'northeast'</span>)<span class="keyword">...</span>
    .plotFlows(sol_bb, sol_bb(<span class="string">'Ball'</span>).u)
title(<span class="string">'Plant Input'</span>)
ylim(<span class="string">'padded'</span>)

<span class="comment">% Plot Output Signal</span>
subplot(2, 1, 2)
HybridPlotBuilder().color(<span class="string">'matlab'</span>)<span class="keyword">...</span>
    .legend({<span class="string">'$h$'</span>, <span class="string">'$v$'</span>}, <span class="string">'location'</span>, <span class="string">'southeast'</span>)<span class="keyword">...</span>
    .plotFlows(sol_bb, sol_bb(<span class="string">'Ball'</span>).y)
title(<span class="string">'Plant Output'</span>)
</pre>
   <img alt="" hspace="5" src="CompositeHybridSystem_demo_05.png" vspace="5"/>
   <h2 id="26">
    Example: Single Subsystem
   </h2>
   <p>
    The
    <tt>
     CompositeHybridSystem
    </tt>
    class can also be used with a single subsystem for cases where you want to be able to modify the feedback functions without modifying the code for the system.
   </p>
   <pre class="codeinput">sys_1 = CompositeHybridSystem(ball_subsys);
sys_1.setFlowInput(1, @(y1, t, j) -5);
sys_1.setJumpInput(1, @(y1, t, j) 0);
sol_1 = sys_1.solve({x_ball_initial}, tspan, jspan);
</pre>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Creating and Simulating Multiple Interlinked Hybrid Systems
% In this document, we demonstrate how to simulate multiple interlinked hybrid systems
% using the <matlab:doc('CompositeHybridSystem') |CompositeHybridSystem|> class. 

%% Mathematical Formulation
% Consider the controlled hybrid systems $\mathcal H_1$ and $\mathcal H_2$ with 
% data $(f_1, g_1, C_1, D_1)$ and $(f_2, g_2, C_2, D_2)$ and state spaces 
% $\mathcal X_1$ and $\mathcal X_2.$ Let $x_1 \in \mathcal X_1$ and $x_2 \in \mathcal X_2.$
% The dynamics of $\mathcal H_1$ and $\mathcal H_2$ are
% 
% $$ \left\{\begin{array}{ll} 
%    \dot{x}_1 = f_1(x_1, u_{C1}, t, j_1) &(x_1, u_{C1}, t, j_1) \in C_1 \\
%    x_1^+ = g_1(x_1, u_{D1}, t, j_1) &(x_1, u_{D1}, t, j_1) \in D_1 
% \end{array} \right. \quad $$ and 
% $$ \quad \left\{\begin{array}{ll} 
%    \dot{x}_2 = f_2(x_2, u_{C2}, t, j_2) &(x_2, u_{C2}, t, j_2) \in C_2 \\
%    x_2^+ = g_2(x_2, u_{D2}, t, j_2) &(x_2, u_{D2}, t, j_2) \in D_2.
% \end{array}. \right. $$
%
% Each subsystem also has output values
% 
% $$ \left\{\begin{array}{l} 
%    y_{C1} = h_{C1}(x_1, u_{C1}, t, j_1) \\
%    y_{D1} = h_{D1}(x_1, u_{D1}, t, j_1)  
% \end{array} \right. \quad $$ and $$ \quad 
%  \left\{\begin{array}{l} 
%    y_{C2} = h_{C1}(x_2, u_{C2}, t, j_2)  \\
%    y_{D2} = h_{D2}(x_2, u_{D2}, t, j_2) .
% \end{array} \right. $$
% 
% Note that $\mathcal H_1$ and $\mathcal H_2$ use the same continuous time
% $t$ but different discrete times $j_1$ and $j_2$ because they jump
% independently of each other.
%
% To create feedback connections between $\mathcal H_1$ and $\mathcal H_2,$ 
% we choose the inputs
%
% $$ \left\{\begin{array}{l}  
%   u_{C1} = \kappa_{1C}(y_{C1}, y_{C2}, t, j_1) \\  
%   u_{D1} = \kappa_{1D}(y_{D1}, y_{D2}, t, j_1)\end{array}\right.\quad $$ and 
% $$ \quad \left\{\begin{array}{l} 
%   u_{C2} = \kappa_{2C}(y_{C1}, y_{C2}, t, j_2) \\
%   u_{D2} = \kappa_{2D}(y_{D1}, y_{D2}, t, j_2)\end{array}.\right.$$ 
%
% We define the system $\tilde H$ as the composition of subsystems 
% $\mathcal H_1$ and $\mathcal H_2.$ The state $\tilde x$ of $\tilde H$ is the
% concatenation of $x_1$ and $x_2$ along with $j_1, j_2\in N$
% that track the discrete times of the subsystems (since they can jump at
% different times). That is, $\tilde x = (x_1, x_2, j_1, j_2).$ 
% The system will flow when both subsystems are in their respective 
% flow sets and to jump whenever either is in their jump set.
% Thus, we use the flow set $\tilde C := C_1 \times C_2,$ and the jump set 
% $\tilde D = (D_1 \times \mathcal X_2) \bigcup (\mathcal X_1 \times D_2).$ 
% In simulations, priority is given to jumps when $x$ in the intesection of $C$ and $D$.
% The flow map is 
%
% $$ \dot{\tilde{x}} = \tilde{f}(\tilde x):= \left[\begin{array}{c}
%       f_1(x_1, u_{1C}, t, j_1) \\ 
%       f_2(x_2, _{2C}, t, j_2) \\ 
%       0 \\ 
%       0 \end{array}\right].$$
%
% The jump map depends on whether $\tilde x$ is in $D_1\times \mathcal X_2$
% or $\mathcal X_1 \times D_2$. If $\tilde x \in D_1\times \mathcal X_2,$
% then
%
% $$\tilde x^+ = \tilde{g}_1(\tilde x):= \left[\begin{array}{c}
%       g_1(x_1, u_{1D}, t, j_1) \\ 
%       x_2 \\ 
%       j_1 + 1 \\ 
%       j_2 \end{array}\right],$$
%
% if $\tilde x \in \mathcal X_1 \times D_2,$ then
%
% $$\tilde x^+ = \tilde{g}_2(\tilde x):= \left[\begin{array}{c}
%       x_1 \\ 
%       g_2(x_2, u_{2D}, t, j_2) \\ 
%       j_1 \\ 
%       j_2 + 1 \end{array}\right],$$
% 
% and if $\tilde x \in D_1 \times D_2,$
% then 
% 
% $$\tilde x^+ = \tilde{g}_2(\tilde x):= \left[\begin{array}{c}
%       g_1(x_1, u_{1D}, t, j_1) \\ 
%       g_2(x_2, u_{2D}, t, j_2) \\ 
%       j_1 + 1\\ 
%       j_2 + 1 \end{array}\right].$$
% 

%% Outline of How To Create a Composite System
% To implement a composite hyrbid system, we use the 
% |CompositeHybridSystem| and |HybridSubsytem| classes. Each
% |CompositeHybridSystem| contains one or more |HybridSubsystem| objects.
% The following diagram shows the relationship between classes. An open
% arrowhead indicates a subclass/superclass relationship. (Note that
% |HybridSubsystem| is not a subclass of |HybridSystem|.)
% 
% <<images/system_hierarchy.svg>>
% 
% Implementing a composite system consists of three steps:
%
% # Create one or more |HybridSubsystem| objects, either by writing custom
% subclasses or using existing classes (such as those in |hybrid.subsystems|).
% # Create a |CompositeHybridSystem| from the collection of |HybridSubsystem|
% objets.
% # Define input functions for each subsystem.
%
% A solution to a |CompositeHybridSystem| can be computed and plotted just like
% any other |HybridSystem| object. Information about subsystem state, input, and
% output values are also provided.

%% Creating Subsystems
% In the Hybrid Equations Toolbox, hybrid subsystems, such as $\mathcal{H}_1$ and
% $\mathcal{H}_2$ above, are represented by the |HybridSubsystem| class.  
% |HybridSubsystem| is an abstract class, which means that some of its methods
% are not fully defined, so a |HybridSubsystem| object cannot be created directly.
% Instead, it is necessary to implement a subclass of |HybridSubsystem| (or use
% an existing subclass) that provides the full definitions of the abstract
% methods in |HybridSubsystem|.
% In this tutorial, we use several |HybridSubsystem| subclasses located in the
% |hybrid.subsystems| package. 
help hybrid.subsystems

%%
% See <matlab:hybrid.internal.openHelp('MATLAB_packages') here> for details 
% regarding namespace packages. 

%% 
% We will look at 
% <matlab:open('hybrid.examples.BouncingBallSubsystem') 
% |hybrid.examples.BouncingBallSubsystem|> as an example of how
% to implement a |HybridSubsystem|. 
% A script for running this example is provided at
% <matlab:open('hybrid.examples.run_bouncing_ball_with_input')
% |hybrid.examples.run_bouncing_ball_with_input|> (the prefix |hybrid.examples.| indicates the 
% <matlab:hybrid.internal.openHelp('MATLAB_packages') package namespace> that 
% contains |BouncingBallSubsystem.m| and |run_bouncing_ball_with_input.m|).
% Mathematically, we write the hybrid subsystem as
% 
% $$ \mathcal{H}_{\mathrm{BB}}:\left\{\begin{array}{ll} 
%    \dot{x} = f_{\mathrm{BB}}(x) := \left[\matrix{x_2 \\ -\gamma}\right]
%       & x \in C_{\mathrm{BB}} := \{(x_1, x_2) \in R^2 \mid x_1 \geq 0 \textrm{ or } x_2 \geq 0\} \\
%    x^+ = g_{\mathrm{BB}}(x, u_{D}) := \left[\matrix{x_1 \\ -\lambda x_2}\right] 
%                                       + \left[\matrix{0 \\ 1}\right]u_D
%       & x \in D_{\mathrm{BB}} := \{(x_1, x_2) \in R^2 \mid x_1 \leq 0, x_2 \leq 0\}
% \end{array} \right.$$
% 
% The bouncing ball subsystem is translated into MATLAB code as follows.
% 
% <include>BouncingBallSubsystem.m</include>
%
% In the constructor for |BouncingBallSubsystem|, the state, input,
% and output dimensions and the output function are set by passing values to the
% superclass constructor |obj@HybridSubsystem|. The |flowMap|, |jumpMap|,
% |flowSetIndicator|, and |jumpSetIndicator| functions are defined similarly to
% the corresponding functions in |HybridSystem| classes with two exceptions: 
% 
% # The subsystem input $u$ is included as the second input argument for each functions.
% # All four input arguments (i.e., |'x, u, t, j'|) must be included, even if they are
% unused. (Unused arguments can be replaced with |'~'|.)

%% Output Functions
% For each subsystem, the flow output function $h_C$ and a jump output function
% $h_D$ can be set by passing zero, one, or two function handles to the
% |HybridSubsystem| superclass constructor. If no output functions handles are
% given, explictly, then the output functions return the full subsystem state
% $h_C(x) = h_D(x) = x$. If one function handle is given, then it defines output
% for both flows and jumps. If two functions are given, then the first
% defines flow output and the second defines jump output. Both functions must
% have the same size outputs, which match the output_dimension.
% The output function handle must have input arguments in one of the following
% forms: |(x), (x, u), (x, u, t)|, or |(x, u, t, j)|.
% In order for the solver to determine the order to evaluate input and outputs,
% the |u| input argument must be omitted or replaced with |'~'| if it is unused.

%% Defining HybridSubsystems In-Line
% As an alternative to writing new |HybridSubsystem| subclasses, the
% |HybridSubsystemBuilder| class can be used to create |HyrbidSubsystems|
% in-line (see |doc HybridSubsystemBuilder| for details).
HybridSubsystemBuilder()...
    .stateDimension(2)...
    .inputDimension(1)...
    .outputDimension(1)...
    .flowMap(@(x, u) x + [1; 0]*u)...
    .jumpMap(@(x) 0.5*x)...
    .flowSetIndicator(@(x) norm(x) <= 0)...
    .jumpSetIndicator(@(x) norm(x) >= 0)... 
    .flowOutput(@(x) x(1))...
    .jumpOutput(@(x) x(2))...
    .build();

%%
% Creating subsytems with |HybridSubsystemBuilder| is not recommended except for
% prototypes or demonstrations (such as this tutorial) becuase it makes code
% execution slower and dubugging more difficult.

%% Creating a Compositite Hybrid System from Multiple Subsystems
% In this example, two subsystems are created. The first is a bouncing ball with
% controlled impulses applied at each bounce. 
ball_subsys = hybrid.examples.BouncingBallSubsystem();

%%
% The second subsystem is a controller that decides the strength of each
% impluse with the goal of achieving periodic bouncing. The control strategy is
% very simple. At each bounce, the controller resets a timer. If the timer at
% the next bounce is less than the target period, then the strength of the
% impulse is increased, and if it is less, then the impulse is decreased.
% The state of the controller is $(p, \tau)$ where $p$ is the strength of the
% impulse that will be applied at the next jump and $\tau$ is the timer. Let $T$
% be the desired period. Then, the dynamics of the controller are chosen to be
% 
% $$\left\{ \begin{array}{ll} \left[\matrix{ \dot p \\ \dot \tau } \right] =
% \left[\matrix{0 \\ 1}\right] & u \in C := \{0\} \\ \left[\matrix{p^+ \\ \tau^+ } \right] =
% \left[\matrix{\max\{0, p + (T-\tau)\} \\ 0}\right] & u \in D := \{1\} \end{array} \right. .$$
target_period = 2.0;

% For clarity, we name the indices for each component in the state vector.
p_ndx = 1;
tau_ndx = 2;

% During flows, p is constant and tau increases at a constant rate.
f = @(x) [0; 1]; % pdot = 0, taudot = 1.

% At each jump, the controller updates the first component based on whether the
% timer was more or less than the target period.
g = @(x, u) [max(0, x(p_ndx) + target_period-x(tau_ndx)); 0];

controller_subsys = HybridSubsystemBuilder()...
                    .stateDimension(2)... % state: p and \tau
                    .inputDimension(1)... % input: u=1 if ball should bounce and 0 otherwise.
                    .outputDimension(1)... % output: impulse p
                    .flowMap(f)... 
                    .jumpMap(g)...
                    .flowSetIndicator(@(x) 1)...
                    .jumpSetIndicator(@(~, u) u)... % 'u' will be 1 when the ball bounces.
                    .output(@(x) x(p_ndx))... % Output 'p'
                    .build();

%% 
% We can test that the data for the subsystems
% return values of the correct sizes and assert whether particular points are
% inside $C$ or $D$.

 % Evaluates functions at origin and checks output sizes.
ball_subsys.checkFunctions();

% Evaluate functions at x=[10;0] and check output sizes.
ball_subsys.checkFunctions([10; 0]); 

% Above ground.
ball_subsys.assertInC([1; 0]);
ball_subsys.assertNotInD([1; 0]);

% At ground, stationary.
ball_subsys.assertInC([0; 0]); 
ball_subsys.assertInD([0; 0]);

% Below ground, moving down.
ball_subsys.assertNotInC([-1; -1]); 
ball_subsys.assertInD([-1; -1]);
disp('All checks passed.')

%%
% Now that we have two subsystems, we pass these to the
% |CompositeHybridSystem| constructor to create a coupled system.
% There are two forms of the constructor arguments. The first is to simply pass
% the list of subsystems. 
% 
%   sys = CompositeHybridSystem(bb_plant, bb_controller);
% 
% Alternatively, names can be given to each subsystem by passing strings before
% each subsystem in the |CompositeHybridSystem| constructor. If any subsystems
% are named, then all the subsystems must be named. 
sys_bb = CompositeHybridSystem('Ball', ball_subsys, 'Controller', controller_subsys)

%% Subsystem Identifiers
% For each subsystem, we define its _subsystem identifiers_ as the following:
% 
% # The positive integer matching the ordinal position of the subsystem in the
% |CompositeHybridSystem| constructor arguments.
% # A refernce to the |HybridSubsystem| object itself (such as the variables
% |ball_subsys| and |controller_subsys|, above). 
% # The subsystem's name, if given in the constructor.
% 
% For example, for the system constructed above, the subsystem identifiers for
% each subsystem are: 
% 
% * |1|, |ball_subsys|, and |'Ball'|.
% * |2|, |controller_subsys|, and |'Controller'|.

%% Input Functions
% Each subsystem has a _flow input function_ and a _jump input function._ 
% The flow input function determines the input values for the subsystem during each
% interval of flow and the jump input function determines the input at
% each jump. 
% The functions |setFlowInput|, and |setJumpInput| set the
% respective input functions for a given subsystem and |setInput| sets both the flow
% input and the jump input to a single function.
% The first argument is a subsystem identifier, described above. 
% The second argument is the input function, given as a function handle. 
% The input function must have one of
% the following forms:
%
% * |@()|
% * |@(y1)|
% * $\vdots$
% * |@(y1, y2, ..., yN)|
% * |@(y1, y2, ..., yN, t)|
% * |@(y1, y2, ..., yN, t, j)|
% where '...' is replaced with the appropriate number of arguments.
% 
%   sys.setJumpInput(1, @(y1, y2) y2); 
%   sys.setInput(bb_controller, @(y1, y2) y2);
%   sys.setFlowInput('Plant', @(y1, y2) y1(1)-y2(1));
% 
% The input functions must have between zero and $N+2$ input arguments,
% where $N$ is the number of subsystems. The first $N$ arguments are passed
% the output values of each corresponding subsystem, and, if present, the
% $N+1$ argument is passed the continuous time |t| for the composite system
% (which equals the continuous time of the subsystems), and the $N+2$ argument is passed the discrete
% time |j| for that subsystem, which is _not_ (in general) the same as the
% discrete time of the composite system.
% 
% As with output functions, any unused input arguments (especially the inputs 
% that recieve outputs from other systems, e.g., |y1|, |y2|,
% etc.) should be omitted or replaced with |'~'| so that the solver can
% determine which order to evaluate the input and output functions.
% 
% For our example, we set the jump input for the ball such that the output of the
% controller is passed as the input to the ball.

sys_bb.setJumpInput('Ball',  @( ~, y_controller) y_controller);

%%
% The input for the controller is set such that the output of the ball's
% |jumpSetIndicator| is passed to the input of the controller. 
% Thus, the input to the controller is 1 if the ball should jump and 0 otherwise.
% This allows the controller to know when the ball hits the ground.
controller_fcn = @(y_ball,  ~) ball_subsys.jumpSetIndicator(y_ball);
sys_bb.setInput('Controller', controller_fcn);

%%
% Calling |sys_bb| without a semicolon prints useful information for verifying
% that the inputs are wired correctly.
sys_bb

%% Computing Solutions
% To compute a solution, we call |solve| on the system, similar to a
% standard |HybridSystem| except that the first argument is a cell array 
% that contains the initial states of each subsystem (rather than passing the
% entire composite state |[x_1; x_2; ... x_N, j_1, j_2, ..., j_N]|). 
% Internally, the solve function
% handles the necessary concatenation of the states and appends the discrete
% time variables |j1| and |j2|. 
x_ball_initial = [1;  0];
x_controller_initial = [0; 0];
x0_cell = {x_ball_initial; x_controller_initial};
tspan = [0, 60];
jspan = [0, 30];
sol_bb = sys_bb.solve(x0_cell, tspan, jspan)

%%
% The |CompositeHybridSystem.solve| function supports the optional arguments
% supported by |HybridSystem.solve|, such as an |HybridSolverConfig| object or
% |'silent'|. See 
% 
%   doc HybridSystem.solve
% 
% and 
% 
%   doc HybridSolverConfig.

%% Plotting Solutions
% Plotting |sol|, we see all of the states of the composite system.
hpb = HybridPlotBuilder().subplots('on');
hpb.title('Ball Subsystem')...
    .labels('$h$', '$v$')...
    .plotFlows(sol_bb.select(1:2)); 
snapnow() % Show current figure in document.

hpb.title('Controller Subsystem')...
    .labels('$u$', '$\tau$')...
    .plotFlows(sol_bb.select(3:4));
snapnow() % Show current figure in document.

hpb.title('Discrete Times')...
    .labels('$j_1$', '$j_2$')...
    .plotFlows(sol_bb.select(5:6));

%% Subsystem Solutions
% The |solve| function returns a |CompositeHybridSolution| object that contains
% all the same information as |HybridSolution|, but allows accessing the
% subsystem solutions individually (which include the state, inputs, and outputs
% for each subsystem).
% The solutions to subsystems can be accessed by placing a subsystem ID within
% parentheses immediately after |sol|.
sol_bb(1);
sol_bb(controller_subsys);
sol_bb('Ball');

%%
% 
% <<images/solution_hierarchy.svg>>
% 

%% 
% Subsystem solutions have all the same properties as a |HybridSolution|, e.g.,
sol_bb('Ball').termination_cause 

%% 
% as well as the input and output values, which are stored in the properties |u|
% and |y|, respectively.
size(sol_bb('Ball').u) 
size(sol_bb('Ball').y) 

%% 
% The subsystem solutions can plotted just like any other |HybridSolution|.
clf
hpb = HybridPlotBuilder().subplots('on')...
    .labels('$h$', '$v$')...
    .titles('Height', 'Velocity');
hpb.plotFlows(sol_bb('Ball'));

%% Plotting Input and Output Signals
% The control signal for a subsystem can be plotted by passing the subsystem
% solution object and the control signal to the plotting functions in
% |HybridPlotBuilder|. If flow inputs and jump inputs are different functions,
% we recommend plotting flows and jumps separately. In our case, the jump input
% was not set, so the plot shows that the values are zero.

clf
% Plot Input Signal
subplot(2, 1, 1)
% We reuse a single HybridPlotBuilder for both plots so they are both included in the legend. 
hpb = HybridPlotBuilder().title('Input Signal').jumpColor('none')...
    .filter(~sol_bb.is_jump_start)...
    .legend('$u_{C}$')...
    .plotFlows(sol_bb, sol_bb('Ball').u); 
hold on
hpb.jumpMarker('*').jumpColor('r').flowColor('none')...
    .filter(sol_bb.is_jump_start)...
    .legend({'$u_D$'}, 'location', 'northeast')...
    .plotFlows(sol_bb, sol_bb('Ball').u)
title('Plant Input')
ylim('padded')

% Plot Output Signal
subplot(2, 1, 2)
HybridPlotBuilder().color('matlab')...
    .legend({'$h$', '$v$'}, 'location', 'southeast')...
    .plotFlows(sol_bb, sol_bb('Ball').y)
title('Plant Output')

%% Example: Single Subsystem
% The |CompositeHybridSystem| class can also be used with a single subsystem
% for cases where you want to be able to modify the feedback functions
% without modifying the code for the system. 
sys_1 = CompositeHybridSystem(ball_subsys);
sys_1.setFlowInput(1, @(y1, t, j) -5);   
sys_1.setJumpInput(1, @(y1, t, j) 0);   
sol_1 = sys_1.solve({x_ball_initial}, tspan, jspan);

##### SOURCE END #####
-->
 </body>
</html>