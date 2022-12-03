<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Creating and Simulating Hybrid Systems
   </h1>
   <!--introduction-->
   <p>
    In this tutorial, we show how to create and solve a hybrid system using the
    <tt>
     HybridSystem
    </tt>
    class. For a brief introduction to hybrid systems, see
    [[here|intro_to_hybrid_systems]]
    .
   </p>
   <!--/introduction-->
   <h2>
    Contents
   </h2>
   <div>
    <ul>
     <li>
      <a href="#1">
       How to create a HybridSystem Subclass
      </a>
     </li>
     <li>
      <a href="#5">
       Asserting Conditions on Hybrid Systems
      </a>
     </li>
     <li>
      <a href="#7">
       Compute Solutions
      </a>
     </li>
     <li>
      <a href="#9">
       Information About Solutions
      </a>
     </li>
     <li>
      <a href="#11">
       Modifying Hybrid Arcs
      </a>
     </li>
     <li>
      <a href="#15">
       Solver Configuration Options
      </a>
     </li>
     <li>
      <a href="#24">
       Concise Hybrid System Definitions
      </a>
     </li>
    </ul>
   </div>
   <h2 id="1">
    How to create a HybridSystem Subclass
   </h2>
   <p>
    In this page, we will consider, as an example, a bouncing ball with state
    <img alt="$x = (x_1, x_2),$" src="HybridSystem_demo_eq00080135423586257326.png" style="width:78px;height:15px;"/>
    where
    <img alt="$h := x_1$" src="HybridSystem_demo_eq12458412910996151950.png" style="width:44px;height:13px;"/>
    is the height of the ball and
    <img alt="$v := x_2$" src="HybridSystem_demo_eq12608205199995062225.png" style="width:44px;height:9px;"/>
    is the vertical velocity. The ball can be modeled as the following hybrid system:
   </p>
   <p>
    <img alt="$$
\left\{\begin{array}{ll}
    \left[\begin{array}{c} \dot x_1 \\ \dot x_2 \end{array}\right]
                   = \left[\begin{array}{c} x_2 \\ -\gamma \end{array}\right]
           &amp; x \in C := \{ (x_1, x_2) \in R^2 \mid x_1 \geq 0 \textrm{ or } x_2 \geq 0 \}
      \\ \\
    \left[\begin{array}{c} x_1^+ \\ x_2^+ \end{array}\right]
                   = \left[\begin{array}{c} x_1 \\ -\lambda x_2 \end{array}\right]
           &amp;x \in D := \{ (x_1, x_2) \in R^2 \mid x_1 \leq 0,\: x_2 \leq 0 \}
\end{array} \right.
$$" src="HybridSystem_demo_eq01955370174982338042.png" style="width:438px;height:89px;"/>
   </p>
   <p>
    where
    <img alt="$\gamma &gt; 0$" src="HybridSystem_demo_eq07815018058333372610.png" style="width:35px;height:14px;"/>
    is the acceleration due to gravity and
    <img alt="$\lambda \geq 0$" src="HybridSystem_demo_eq03312570559620257639.png" style="width:34px;height:13px;"/>
    is the coefficient of restitution when the ball hits the ground.
   </p>
   <p>
    We define a MATLAB implementation of the bouncing ball in
    <tt>
     <a href="matlab:open('hybrid.examples.BouncingBall')">
      hybrid.examples.BouncingBall.m
     </a>
    </tt>
    . A script for running the bouncing ball example is provided at
    <a href="matlab:open('hybrid.examples.run_bouncing_ball')">
     <tt>
      hybrid.examples.run_bouncing_ball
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
     BouncingBall.m
    </tt>
    and
    <tt>
     run_bouncing_ball.m
    </tt>
    ). The structure of
    <tt>
     BouncingBall.m
    </tt>
    is as follows.
   </p>
   <pre class="language-matlab"><span class="keyword">classdef</span> BouncingBall &lt; HybridSystem
    <span class="comment">% Define bouncing ball system as a subclass of HybridSystem.</span>
    <span class="keyword">properties</span>
        <span class="comment">% Define variable class properties.</span>
        <span class="keyword">...</span>
    <span class="keyword">end</span>
    <span class="keyword">properties</span>(SetAccess = immutable)
        <span class="comment">% Define constant (i.e., "immutable") class properties.</span>
        <span class="keyword">...</span>
    <span class="keyword">end</span>
    <span class="keyword">methods</span>
        <span class="comment">% Define functions, including definitions of f, g, C, and D.</span>
        <span class="keyword">...</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>
</pre>
   <p>
    In the first line,
    <tt>
     "classdef BouncingBall  &lt; HybridSystem"
    </tt>
    specifies that
    <tt>
     BouncingBall
    </tt>
    is a subclass of the
    <tt>
     HybridSystem
    </tt>
    class, which means it inherits the attributes of that class. Within MATLAB classes,
    <tt>
     properties
    </tt>
    blocks define variables and constants that can be accessed on instances of the class. For
    <tt>
     BouncingBall
    </tt>
    , there are two
    <tt>
     properties
    </tt>
    blocks. The first defines variable variables for the system parameters
    <img alt="$\gamma$" src="HybridSystem_demo_eq17508378523367818359.png" style="width:8px;height:10px;"/>
    and
    <img alt="$\lambda$" src="HybridSystem_demo_eq14606202617661871665.png" style="width:8px;height:11px;"/>
    .
   </p>
   <pre class="language-matlab"><span class="keyword">classdef</span> BouncingBall &lt; HybridSystem
    <span class="keyword">properties</span>
        gamma = 9.8; <span class="comment">% Acceleration due to gravity.</span>
        lambda = 0.9; <span class="comment">% Coefficient of bounce restitution.</span>
    <span class="keyword">end</span>
    <span class="keyword">...</span>
<span class="keyword">end</span>
</pre>
   <p>
    The second properties block defines constants that cannot be modified. The block attribute
    <tt>
     SetAccess = immutable
    </tt>
    means that the values cannot be changed once an object is constructed. We define two "index" constants that are useful for referencing components of the state vector
    <tt>
     x
    </tt>
    .
   </p>
   <pre class="language-matlab"><span class="keyword">classdef</span> BouncingBall &lt; HybridSystem
    <span class="keyword">...</span>
    <span class="keyword">properties</span>(SetAccess = immutable)
        <span class="comment">% The index of 'height' component within the state vector 'x'.</span>
        height_index = 1;
        <span class="comment">% The index of 'velocity' component within the state vector 'x'.</span>
        velocity_index = 2;
    <span class="keyword">end</span>
    <span class="keyword">...</span>
<span class="keyword">end</span>
</pre>
   <p>
    For more complicated systems, it is sometimes useful to define constants for a range of indices. For example, if
    <img alt="$u, v \in \mathbf{R}^{4}$" src="HybridSystem_demo_eq16208374961680633379.png" style="width:58px;height:16px;"/>
    and
   </p>
   <p>
    <img alt="$$x = \left[\begin{array}{c} u, v \end{array}\right],$$" src="HybridSystem_demo_eq09729852365959953811.png" style="width:83px;height:18px;"/>
   </p>
   <p>
    then we could define the following immutable properties:
   </p>
   <pre class="language-matlab">v_indices = 1:4;
u_indices = 4 + (1:4); <span class="comment">% These parentheses are important!</span>
</pre>
   <p>
    Then, we can extract
    <tt>
     u
    </tt>
    and
    <tt>
     v
    </tt>
    from
    <tt>
     x
    </tt>
    as
   </p>
   <pre class="language-matlab">v = x(v_indices);
u = x(u_indices);
</pre>
   <p>
    Next, in
    <tt>
     BouncingBall
    </tt>
    , the
    <tt>
     methods
    </tt>
    block defines functions that can be called on
    <tt>
     BouncingBall
    </tt>
    objects. Every subclass of
    <tt>
     HybridSystem
    </tt>
    must define the functions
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
    . The indicator functions must return
    <tt>
     1
    </tt>
    inside their respective sets and
    <tt>
     0
    </tt>
    otherwise.
   </p>
   <pre class="language-matlab"><span class="keyword">function</span> xdot = flowMap(this, x, t, j)
    <span class="comment">% Define the flow map f.</span>
    <span class="comment">% Set xdot to the value of f(x, t, j).</span>
    <span class="keyword">...</span>
<span class="keyword">end</span>
</pre>
   <pre class="language-matlab"><span class="keyword">function</span> xplus = jumpMap(this, x, t, j)
    <span class="comment">% Define the jump map g.</span>
    <span class="comment">% Set xplus to the value of g(x, t, j).</span>
    <span class="keyword">...</span>
<span class="keyword">end</span>
</pre>
   <pre class="language-matlab"><span class="keyword">function</span> inC = flowSetIndicator(this, x, t, j)
    <span class="comment">% Define the flow set C.</span>
    <span class="comment">% Set 'inC' to 1 if 'x' is in the flow set C and to 0 otherwise.</span>
    <span class="keyword">...</span>
<span class="keyword">end</span>
</pre>
   <pre class="language-matlab"><span class="keyword">function</span> inD = jumpSetIndicator(this, x, t, j)
    <span class="comment">% Define the flow set C.</span>
    <span class="comment">% Set 'inD' to 1 if 'x' is in the jump set D and to 0 otherwise.</span>
    <span class="keyword">...</span>
<span class="keyword">end</span>
</pre>
   <p>
    Notice that the first argument in each function method is
    <tt>
     this
    </tt>
    , which provides a reference to the object on which the function was called. The object's properties are referenced within the methods using
    <tt>
     this.gamma
    </tt>
    ,
    <tt>
     this.lambda
    </tt>
    , etc. After the
    <tt>
     this
    </tt>
    argument, there must be one, two, or three arguments that are either
    <tt>
     (x)
    </tt>
    ,
    <tt>
     (x, t)
    </tt>
    , or
    <tt>
     (x, t, j)
    </tt>
    , as needed. The full class definition of
    <tt>
     BouncingBall
    </tt>
    is shown next.
   </p>
   <pre class="language-matlab">
<span class="keyword">classdef</span> BouncingBall &lt; HybridSystem
    <span class="comment">% A bouncing ball modeled as a HybridSystem subclass.</span>

    <span class="comment">% Define variable properties that can be modified.</span>
    <span class="keyword">properties</span>
        gamma = 9.8;  <span class="comment">% Acceleration due to gravity.</span>
        lambda = 0.9; <span class="comment">% Coefficient of restitution.</span>
    <span class="keyword">end</span>

    <span class="comment">% Define constant properties that cannot be modified (i.e., "immutable").</span>
    <span class="keyword">properties</span>(SetAccess = immutable) 
        <span class="comment">% The index of 'height' component </span>
        <span class="comment">% within the state vector 'x'. </span>
        height_index = 1;
        
        <span class="comment">% The index of 'velocity' component </span>
        <span class="comment">% within the state vector 'x'. </span>
        velocity_index = 2;
    <span class="keyword">end</span>

    <span class="keyword">methods</span> 
        <span class="keyword">function</span> this = BouncingBall()
            <span class="comment">% Constructor for instances of the BouncingBall class.</span>

            <span class="comment">% Call the constructor for the HybridSystem superclass and</span>
            <span class="comment">% pass it the state dimension. This is not strictly necessary, </span>
            <span class="comment">% but it enables more error checking.</span>
            state_dim = 2;
            this = this@HybridSystem(state_dim);
        <span class="keyword">end</span>

        <span class="comment">% To define the data of the system, we implement </span>
        <span class="comment">% the abstract functions from HybridSystem.m</span>

        <span class="keyword">function</span> xdot = flowMap(this, x, t, j)
            <span class="comment">% Extract the state components.</span>
            v = x(this.velocity_index);

            <span class="comment">% Define the value of f(x). </span>
            xdot = [v; -this.gamma];
        <span class="keyword">end</span>

        <span class="keyword">function</span> xplus = jumpMap(this, x)
            <span class="comment">% Extract the state components.</span>
            h = x(this.height_index);
            v = x(this.velocity_index);

            <span class="comment">% Define the value of g(x). </span>
            xplus = [h; -this.lambda*v];
        <span class="keyword">end</span>
        
        <span class="keyword">function</span> inC = flowSetIndicator(this, x)
            <span class="comment">% Extract the state components.</span>
            h = x(this.height_index);
            v = x(this.velocity_index);

            <span class="comment">% Set 'inC' to 1 if 'x' is in the flow set and to 0 otherwise.</span>
            inC = (h &gt;= 0) || (v &gt;= 0);
        <span class="keyword">end</span>

        <span class="keyword">function</span> inD = jumpSetIndicator(this, x)
            <span class="comment">% Extract the state components.</span>
            h = x(this.height_index);
            v = x(this.velocity_index);

            <span class="comment">% Set 'inD' to 1 if 'x' is in the jump set and to 0 otherwise.</span>
            inD = (h &lt;= 0) &amp;&amp; (v &lt;= 0);
        <span class="keyword">end</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <p>
    An instance of the
    <tt>
     BouncingBall
    </tt>
    class is then created as follows:
   </p>
   <pre class="codeinput">bb_system = hybrid.examples.BouncingBall();
</pre>
   <p>
    Values of the properties can be modified using dot indexing on the object:
   </p>
   <pre class="codeinput">bb_system.gamma = 3.72;
bb_system.lambda = 0.8;
</pre>
   <p>
    For more information about writing MATLAB classes, see the
    <a href="https://www.mathworks.com/help/matlab/matlab_oop/create-a-simple-class.html">
     online MATLAB documentation
    </a>
    .
   </p>
   <p>
    WARNING: The functions
    <tt>
     flowMap
    </tt>
    ,
    <tt>
     flowSetIndicator
    </tt>
    , and
    <tt>
     jumpSetIndicator
    </tt>
    must be deterministic—each time they are called for a given set of inputs
    <tt>
     (x, t, j)
    </tt>
    , they must return the same output values. In other words,
    <tt>
     flowMap
    </tt>
    ,
    <tt>
     flowSetIndicator
    </tt>
    , and
    <tt>
     jumpSetIndicator
    </tt>
    must be
    <i>
     functions
    </i>
    in the mathematical sense. If they depend on system parameters stored as object properties, then those parameters must be constant during each execution of
    <tt>
     HybridSystem.solve
    </tt>
    (described below). It is okay to change the system parameters in between calls to
    <tt>
     solve
    </tt>
    , but all values that change during a solution, must be included in the state vector
    <tt>
     x
    </tt>
    .
   </p>
   <p>
    The reason for this warning is that modifying system parameters within
    <tt>
     flowMap
    </tt>
    ,
    <tt>
     flowSetIndicator
    </tt>
    , or
    <tt>
     jumpSetIndicator
    </tt>
    will produce unpredictable behavior because the hybrid solver does not move monotonically forward in time; Sometimes, the solver backtracks while computing a solution to
    <img alt="$\dot{x} = f(x),$" src="HybridSystem_demo_eq06396827663402769090.png" style="width:60px;height:15px;"/>
    such as when searching for the time when
    <img alt="$x$" src="HybridSystem_demo_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    enters
    <img alt="$D$" src="HybridSystem_demo_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    or leaves
    <img alt="$C$" src="HybridSystem_demo_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    . The
    <tt>
     jumpMap
    </tt>
    , on the other hand, can be nondeterministic, such as including random noise, without causing the same sort of problems because the solver never backtracks across a jump.
   </p>
   <p>
    To protect against accidentally modifying system parameters, each parameter can be stored as an
    <a href="https://www.mathworks.com/help/matlab/matlab_oop/mutable-and-immutable-properties.html">
     immutable object property
    </a>
    that is set when the
    <tt>
     HybridSystem
    </tt>
    object is constructed. The value of an immutable property cannot be modified after an object is created. An example of how to implement an immutable property is included here:
   </p>
   <pre class="language-matlab"><span class="keyword">classdef</span> MyHybridSystem &lt; HybridSystem
   <span class="keyword">properties</span>(SetAccess=immutable)
       my_property <span class="comment">% cannot be modified except in the constructor</span>
   <span class="keyword">end</span>
   <span class="keyword">methods</span>
       <span class="keyword">function</span> this = MyHybridSystem(my_property) <span class="comment">% Constructor</span>
           this.my_property = my_property; <span class="comment">% set immutable property value.</span>
       <span class="keyword">end</span>
   <span class="keyword">end</span>
<span class="keyword">end</span>
</pre>
   <p>
    The value of
    <tt>
     my_property
    </tt>
    is set when a
    <tt>
     MyHybridSystem
    </tt>
    is constructed:
   </p>
   <pre class="language-matlab">sys = MyHybridSystem(3.14);
assert(sys.my_property == 3.14)
</pre>
   <p>
    For more information about immutable properties see the MATLAB documentation
    <a href="https://www.mathworks.com/help/matlab/matlab_oop/mutable-and-immutable-properties.html">
     here
    </a>
    .
   </p>
   <h2 id="5">
    Asserting Conditions on Hybrid Systems
   </h2>
   <p>
    When implementing a hybrid system, it is helpful to verify that certain points are or are not in
    <img alt="$C$" src="HybridSystem_demo_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    or in
    <img alt="$D.$" src="HybridSystem_demo_eq13236519913524829366.png" style="width:16px;height:10px;"/>
    This is accomplished in
    <tt>
     HybridSystem
    </tt>
    with four functions:
    <tt>
     assertInC
    </tt>
    ,
    <tt>
     assertInD
    </tt>
    ,
    <tt>
     assertNotInC
    </tt>
    , and
    <tt>
     assertNotInD
    </tt>
    .
   </p>
   <pre class="codeinput"><span class="comment">% Define some points.</span>
x_ball_above_ground = [1; 0];
x_ball_at_ground    = [0; 0]; <span class="comment">% and stationary</span>
x_ball_below_ground = [-1; -1]; <span class="comment">% and moving down</span>

<span class="comment">% Check the above-ground point.</span>
bb_system.assertInC(x_ball_above_ground);
bb_system.assertNotInD(x_ball_above_ground);

<span class="comment">% Check the at-ground point.</span>
bb_system.assertInC(x_ball_at_ground);
bb_system.assertInD(x_ball_at_ground);

<span class="comment">% Check the below-ground point.</span>
bb_system.assertNotInC(x_ball_below_ground);
bb_system.assertInD(x_ball_below_ground);
</pre>
   <p>
    In addition to checking that a given point is in the desired set, the functions
    <tt>
     assertInC
    </tt>
    ,
    <tt>
     assertInD
    </tt>
    check that the flow or jump map, respectively, can be evaluated at the point and produces a vector with the correct dimensions.
   </p>
   <p>
    If an assertion fails, as in following code, then an error is thrown and execution is terminated (unless caught by a try-catch block):
   </p>
   <pre class="codeinput"><span class="keyword">try</span>
    bb_system.assertInD(x_ball_above_ground) <span class="comment">% This fails.</span>
<span class="keyword">catch</span> e
    fprintf(2,<span class="string">'Error: %s\n'</span>, e.message);
<span class="keyword">end</span>
</pre>
   <pre class="codeoutput">Error: The point
  x: [1;0]
was expected to be inside D but was not.
</pre>
   <h2 id="7">
    Compute Solutions
   </h2>
   <p>
    A numerical approximation of a solution to the hybrid system is computed by calling the
    <tt>
     solve
    </tt>
    function. The
    <tt>
     solve
    </tt>
    function returns a
    <tt>
     HybridSolution
    </tt>
    object that contains information about the (approximate) solution (use the properties
    <tt>
     t
    </tt>
    ,
    <tt>
     j
    </tt>
    , and
    <tt>
     x
    </tt>
    to recover the standard output from
    <tt>
     HyEQSolver
    </tt>
    ). To compute a solution, pass the initial state and time spans to the
    <tt>
     solve
    </tt>
    function (
    <tt>
     solve
    </tt>
    is defined in the
    <tt>
     HybridSystem
    </tt>
    class and
    <tt>
     bb_system
    </tt>
    is a
    <tt>
     HybridSystem
    </tt>
    object because
    <tt>
     BouncingBall
    </tt>
    is a subclass of
    <tt>
     HybridSystem
    </tt>
    ). Optionally, a
    <tt>
     HybridSolverConfig
    </tt>
    object can be passed to the solver to set various configurations (see below).
   </p>
   <pre class="codeinput">x0 = [10, 0];
tspan = [0, 20];
jspan = [0, 30];
config = HybridSolverConfig(<span class="string">'refine'</span>, 32); <span class="comment">% Improves plot smoothness for demo.</span>
sol = bb_system.solve(x0, tspan, jspan, config);
plotFlows(sol); <span class="comment">% Display solution</span>
</pre>
   <img alt="" hspace="5" src="HybridSystem_demo_01.png" vspace="5"/>
   <p>
    The use of
    <tt>
     HybridSolverConfig
    </tt>
    is described below, in
    <a href="#configuration_options">
     "Solver Configuration Options"
    </a>
   </p>
   <p>
    The option
    <tt>
     'refine'
    </tt>
    for
    <tt>
     HybridSolverConfig
    </tt>
    causes computed ODE solutions to be smoothly interpolated between timesteps. For documentation about plotting hybrid arcs, see
    [[Plotting Hybrid Arcs|HybridPlotBuilder_demo]]
    .
   </p>
   <h2 id="9">
    Information About Solutions
   </h2>
   <p>
    The return value of the
    <tt>
     solve
    </tt>
    method is a
    <tt>
     HybridSolution
    </tt>
    object that contains information about the solution.
   </p>
   <pre class="codeinput">sol
</pre>
   <pre class="codeoutput">sol = 
  HybridSolution with properties:

                      x0: [2×1 double]
                      xf: [2×1 double]
       termination_cause: T_REACHED_END_OF_TSPAN
                       t: [4111×1 double]
                       j: [4111×1 double]
                       x: [4111×2 double]
            flow_lengths: [15×1 double]
              jump_times: [14×1 double]
    shortest_flow_length: 0.1515
       total_flow_length: 20
              jump_count: 14
</pre>
   <p>
    A description of each
    <tt>
     HybridSolution
    </tt>
    property is as follows:
   </p>
   <div>
    <ul>
     <li>
      <tt>
       t
      </tt>
      : The continuous time values of the solution's hybrid time domain.
     </li>
     <li>
      <tt>
       j
      </tt>
      : The discrete time values of the solution's hybrid time domain.
     </li>
     <li>
      <tt>
       x
      </tt>
      : The state vector of the solution.
     </li>
     <li>
      <tt>
       x0
      </tt>
      : The initial state of the solution.
     </li>
     <li>
      <tt>
       xf
      </tt>
      : The final state of the solution.
     </li>
     <li>
      <tt>
       flow_lengths
      </tt>
      : the durations of each interval of flow.
     </li>
     <li>
      <tt>
       jump_times
      </tt>
      : the continuous times when each jump occured.
     </li>
     <li>
      <tt>
       shortest_flow_length
      </tt>
      : the length of the shortest interval of flow.
     </li>
     <li>
      <tt>
       total_flow_length
      </tt>
      : the length of the entire solution in continuous time.
     </li>
     <li>
      <tt>
       jump_count
      </tt>
      : the number of discrete jumps.
     </li>
     <li>
      <tt>
       termination_cause
      </tt>
      : the reason that the solution terminated.
     </li>
    </ul>
   </div>
   <p>
    The possible values for
    <tt>
     termination_cause
    </tt>
    are
   </p>
   <div>
    <ul>
     <li>
      <tt>
       STATE_IS_INFINITE
      </tt>
     </li>
     <li>
      <tt>
       STATE_IS_NAN
      </tt>
     </li>
     <li>
      <tt>
       STATE_NOT_IN_C_UNION_D
      </tt>
     </li>
     <li>
      <tt>
       T_REACHED_END_OF_TSPAN
      </tt>
     </li>
     <li>
      <tt>
       J_REACHED_END_OF_JSPAN
      </tt>
     </li>
     <li>
      <tt>
       CANCELED
      </tt>
     </li>
    </ul>
   </div>
   <h2 id="11">
    Modifying Hybrid Arcs
   </h2>
   <p>
    Often, after calculating a solution to a hybrid system, we wish to manipulate the resulting data, such as evaluating a function along the solution, removing some of the components, or truncating the hybrid domain. Several functions to this end are included in the
    <tt>
     HybridArc
    </tt>
    class (
    <tt>
     HybridSolution
    </tt>
    is a subclass of
    <tt>
     HybridArc
    </tt>
    , so the solutions generated by
    <tt>
     HybridSystem.solve
    </tt>
    are
    <tt>
     HybridArc
    </tt>
    objects). In particular, the functions are
    <tt>
     select
    </tt>
    ,
    <tt>
     transform
    </tt>
    ,
    <tt>
     restrictT
    </tt>
    and
    <tt>
     restrictJ
    </tt>
    . See
    <tt>
     <a href="matlab:doc('HybridArc')">
      doc('HybridArc')
     </a>
    </tt>
    for details.
   </p>
   <pre class="codeinput">hybrid_arc = sol.select(1);                   <span class="comment">% Pick the 1st component.</span>
hybrid_arc = hybrid_arc.transform(@(x) -x);   <span class="comment">% Negate the value.</span>
hybrid_arc = hybrid_arc.restrictT([1.5, 12]); <span class="comment">% Truncate to t-values between 4.5 and 7.</span>
hybrid_arc = hybrid_arc.restrictJ([2, inf]);  <span class="comment">% Truncate to j-values &gt;= 2.</span>

<span class="comment">% Plot hybrid arcs</span>
clf
hpb = HybridPlotBuilder();
hpb.color(<span class="string">'black'</span>).legend(<span class="string">'Original'</span>).plotFlows(sol.select(1));
hold <span class="string">on</span>
hpb.color(<span class="string">'red'</span>).legend(<span class="string">'Modified'</span>).plotFlows(hybrid_arc)
</pre>
   <img alt="" hspace="5" src="HybridSystem_demo_02.png" vspace="5"/>
   <p>
    <b>
     Example:
    </b>
    Suppose we want to compute the total energy of the bouncing ball:
   </p>
   <p>
    <img alt="$$E(x) = \gamma x_1 + \frac{1}{2} x_2^2.$$" src="HybridSystem_demo_eq14543380187058855037.png" style="width:120px;height:30px;"/>
   </p>
   <p>
    We can map the
    <tt>
     HybridArc
    </tt>
    object
    <tt>
     sol
    </tt>
    to a new
    <tt>
     HybridArc
    </tt>
    with the
    <tt>
     transform
    </tt>
    function. (Note that the state dimension before (
    <img alt="$n=2$" src="HybridSystem_demo_eq03252347033403533598.png" style="width:35px;height:10px;"/>
    ) and after (
    <img alt="$n=1$" src="HybridSystem_demo_eq17081986097113355080.png" style="width:34px;height:10px;"/>
    ) are not the same.)
   </p>
   <pre class="codeinput">clf
energy_fnc = @(x) bb_system.gamma*x(1) + 0.5*x(2)^2;
plotFlows(sol.transform(energy_fnc))
title(<span class="string">'Total Energy of Bouncing Ball'</span>)
ylabel(<span class="string">'Energy'</span>)
</pre>
   <img alt="" hspace="5" src="HybridSystem_demo_03.png" vspace="5"/>
   <p>
    You can also construct a
    <tt>
     HybridArc
    </tt>
    directly from the values of
    <tt>
     t
    </tt>
    ,
    <tt>
     j
    </tt>
    , and
    <tt>
     x
    </tt>
    as follows:
   </p>
   <pre class="codeinput">t = linspace(0, 10, 100)'; <span class="comment">% Must be a column vector</span>
j = zeros(100, 1);
x = t.^2;
hybrid_arc = HybridArc(t, j, x)
</pre>
   <pre class="codeoutput">hybrid_arc = 
  HybridArc with properties:

                       t: [100×1 double]
                       j: [100×1 double]
                       x: [100×1 double]
            flow_lengths: 10
              jump_times: [0×1 double]
    shortest_flow_length: 10
       total_flow_length: 10
              jump_count: 0
</pre>
   <p>
    <p id="configuration_options">
     <!--Tag for linking to next section. We place it here to compenesate for
      MATLAB's misalignment when opening links to subsections.-->
    </p>
    <h2 id="15">
     Solver Configuration Options
    </h2>
    <p>
     To configure the hybrid solver, create a
     <tt>
      HybridSolverConfig
     </tt>
     object and pass it to
     <tt>
      solve
     </tt>
     as follows:
    </p>
    <pre class="codeinput">config = HybridSolverConfig(<span class="string">'AbsTol'</span>, 1e-3);
bb_system.solve(x0, tspan, jspan, config);
</pre>
    <p>
     There are three categories of options that can be configured with
     <tt>
      HybridSolverConfig
     </tt>
     :
    </p>
    <div>
     <ol>
      <li>
       Jump/Flow Priority for determining the behavior of solutions in
       <img alt="$C \cap D$" src="HybridSystem_demo_eq11999994980825877005.png" style="width:39px;height:11px;"/>
       .
      </li>
      <li>
       ODE solver options.
      </li>
      <li>
       Hybrid solver progress updates options.
      </li>
     </ol>
    </div>
    <p>
     <h3>
      Jump/Flow Priority
     </h3>
    </p>
    <p>
     By default, the hybrid solver gives precedence to jumps when the solution is in the intersection of the flow and jump sets. This can be changed by setting the
     <tt>
      priority
     </tt>
     to one of the (case insensitive) strings
     <tt>
      'flow'
     </tt>
     or
     <tt>
      'jump'
     </tt>
     . For an example for how changing the priority affects solutions, see
     [[Behavior in the Intersection of C and D|Help_behavior_in_C_intersection_D]]
     (the linked example uses Simulink instead of MATLAB, which has an additional "random" priority mode, not currently supported in the MATLAB HyEQ library).
    </p>
    <pre class="codeinput">config.priority(<span class="string">'flow'</span>);
config.priority(<span class="string">'jump'</span>);
</pre>
    <p>
     <h3>
      ODE Solver Options
     </h3>
    </p>
    <p>
     The ODE solver function and solver options can be modified in
     <tt>
      config
     </tt>
     . To set the ODE solver, pass the name of the ODE solver function name to the
     <tt>
      odeSolver
     </tt>
     function. The default is
     <tt>
      'ode45'
     </tt>
     . For guidence in picking an ODE solver, see
     <a href="https://www.mathworks.com/help/matlab/math/choose-an-ode-solver.html">
      this list
     </a>
     .
    </p>
    <pre class="codeinput">config.odeSolver(<span class="string">'ode23s'</span>);
</pre>
    <p>
     Most of the options for the builtin MATLAB ODE solvers (described
     <a href="matlab:doc('odeset')">
      here
     </a>
     ) can be set within
     <tt>
      HybridSolverConfig
     </tt>
     . A list of supported functions is provided below. To set an ODE solver option, use the
     <tt>
      odeOption
     </tt>
     function:
    </p>
    <pre class="codeinput">config.odeOption(<span class="string">'AbsTol'</span>, 1e-3); <span class="comment">% Set the absolute error tolerance for each time step.</span>
</pre>
    <p>
     Several commonly used options can be set by passing name-value pairs to the
     <tt>
      HybridSolverConfig
     </tt>
     constructor. The options that can be set this way are
     <tt>
      'odeSolver'
     </tt>
     ,
     <tt>
      'RelTol'
     </tt>
     ,
     <tt>
      'AbsTol'
     </tt>
     ,
     <tt>
      'MaxStep'
     </tt>
     ,
     <tt>
      'Jacobian'
     </tt>
     , and
     <tt>
      'Refine'
     </tt>
     .
    </p>
    <pre class="codeinput">config = HybridSolverConfig(<span class="string">'odeSolver'</span>, <span class="string">'ode23s'</span>, <span class="keyword">...</span>
                            <span class="string">'RelTol'</span>, 1e-3, <span class="string">'AbsTol'</span>, 1e-4,  <span class="keyword">...</span>
                            <span class="string">'MaxStep'</span>, 0.5, <span class="string">'Refine'</span>, 4);

<span class="comment">% Display the options struct.</span>
config.ode_options
</pre>
    <pre class="codeoutput">ans = 
  struct with fields:

              AbsTol: 1.0000e-04
                 BDF: []
              Events: []
         InitialStep: []
            Jacobian: []
           JConstant: []
            JPattern: []
                Mass: []
        MassSingular: []
            MaxOrder: []
             MaxStep: 0.5000
         NonNegative: []
         NormControl: []
           OutputFcn: []
           OutputSel: []
              Refine: 4
              RelTol: 1.0000e-03
               Stats: []
          Vectorized: []
    MStateDependence: []
           MvPattern: []
        InitialSlope: []
</pre>
    <p>
     Some of the ODE solver options have not been tested with the hybrid equation solver. The following table lists all ODE solver options and information about whether the HyEQ solver supports each. For a description of each option, see
     <tt>
      <a href="matlab:doc('odeset')">
       doc('odeset')
      </a>
      .
     </tt>
    </p>
    <p>
     <table>
      <tr>
       <th>
        ODE Option
       </th>
       <th>
        Supported?
       </th>
      </tr>
      <tr>
       <td>
        RelTol
       </td>
       <td>
        Yes
       </td>
      </tr>
      <tr>
       <td>
        AbsTol
       </td>
       <td>
        Yes
       </td>
      </tr>
      <tr>
       <td>
        NormControl
       </td>
       <td>
        Untested
       </td>
      </tr>
      <tr>
       <td>
        NonNegative
       </td>
       <td>
        Untested
       </td>
      </tr>
      <tr>
       <td>
        OutputFcn
       </td>
       <td>
        No. Use 'progress' function.
       </td>
      </tr>
      <tr>
       <td>
        OutputSel
       </td>
       <td>
        Untested
       </td>
      </tr>
      <tr>
       <td>
        Refine
       </td>
       <td>
        Yes
       </td>
      </tr>
      <tr>
       <td>
        Stats
       </td>
       <td>
        Yes, but will print stats
        after each interval of flow.
       </td>
      </tr>
      <tr>
       <td>
        InitialStep
       </td>
       <td>
        Untested
       </td>
      </tr>
      <tr>
       <td>
        MaxStep
       </td>
       <td>
        Yes
       </td>
      </tr>
      <tr>
       <td>
        Events
       </td>
       <td>
        No
       </td>
      </tr>
      <tr>
       <td>
        Jacobian
       </td>
       <td>
        Yes
       </td>
      </tr>
      <tr>
       <td>
        JPattern
       </td>
       <td>
        Yes
       </td>
      </tr>
      <tr>
       <td>
        Vectorized
       </td>
       <td>
        Untested, but probably won't work.
       </td>
      </tr>
      <tr>
       <td>
        Mass
       </td>
       <td>
        Untested
       </td>
      </tr>
      <tr>
       <td>
        MStateDependence
       </td>
       <td>
        Untested
       </td>
      </tr>
      <tr>
       <td>
        MvPattern
       </td>
       <td>
        Untested
       </td>
      </tr>
      <tr>
       <td>
        MassSingular
       </td>
       <td>
        Untested
       </td>
      </tr>
      <tr>
       <td>
        InitialSlope
       </td>
       <td>
        Yes, for DAEs
       </td>
      </tr>
     </table>
    </p>
    <p>
     <h3>
      Progress Updates
     </h3>
    </p>
    <p>
     Computing a hybrid solution can take considerable time, so progress updates are displayed. Progress updates can be disabled by passing
     <tt>
      'silent'
     </tt>
     to
     <tt>
      config.progess()
     </tt>
     .
    </p>
    <pre class="codeinput">config.progress(<span class="string">'silent'</span>);

<span class="comment">% To restore the default behavior:</span>
config.progress(<span class="string">'popup'</span>);
</pre>
    <p>
     For brevity,
     <tt>
      'silent'
     </tt>
     can be also be passed as the first argument to the
     <tt>
      HybridSolverConfig
     </tt>
     constructor.
    </p>
    <pre class="language-matlab">HybridSolverConfig(<span class="string">'silent'</span>, &lt;other options&gt;);
</pre>
    <p>
     Alternatively,
     <tt>
      'silent'
     </tt>
     can be passed directly to
     <tt>
      solve
     </tt>
     in place of
     <tt>
      config
     </tt>
     , if no other solver configurations are desired.
    </p>
    <pre class="language-matlab">bb_system.solve(x0, tspan, jspan, <span class="string">'silent'</span>);
</pre>
    <h2 id="24">
     Concise Hybrid System Definitions
    </h2>
    <p>
     We also provide a quicker way to create a hybrid system in-line instead of creating a new subclass of HybridSystem. This approach creates systems that are slower to solve and harder to debug, so use with care—creating a subclass of
     <tt>
      HybridSystem
     </tt>
     is the recommended method for defining complicated systems.
    </p>
    <pre class="codeinput">system_inline = HybridSystemBuilder() <span class="keyword">...</span>
            .f(@(x, t) t*x) <span class="keyword">...</span>
            .g(@(x) -x/2) <span class="keyword">...</span>
            .C(@(x) 1) <span class="keyword">...</span>
            .D(@(x, t, j) abs(x) &gt;= j) <span class="keyword">...</span>
            .build();
sol_inline = system_inline.solve(0.5, [0, 10], [0, 10]);
</pre>
    <p>
     The functions
     <tt>
      f
     </tt>
     ,
     <tt>
      g
     </tt>
     ,
     <tt>
      C
     </tt>
     and
     <tt>
      D
     </tt>
     can have 1, 2, or 3 input arguments, namely
     <tt>
      (x)
     </tt>
     ,
     <tt>
      (x,t)
     </tt>
     , or
     <tt>
      (x, t, j)
     </tt>
     .
    </p>
    <p>
     The definition of hybrid systems can be made even more concise by passing function handles for
     <tt>
      f
     </tt>
     ,
     <tt>
      g
     </tt>
     ,
     <tt>
      C
     </tt>
     and
     <tt>
      D
     </tt>
     to the
     <tt>
      HybridSystem
     </tt>
     function, which constructs a
     <tt>
      HybridSystem
     </tt>
     with the given data. Again, this approach is slower and harder to debug, so it is not generally recommended.
    </p>
    <pre class="codeinput">f = @(x, t) t*x;
g = @(x) -x/2;
C = @(x) 1;
D = @(x, t, j) abs(x) &gt;= j;
system_inline = HybridSystem(f, g, C, D);
</pre>
   </p>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Creating and Simulating Hybrid Systems
% In this tutorial, we show how to create and solve a hybrid system 
% using the |HybridSystem| class. For a brief introduction to hybrid systems, 
% see 
% <matlab:hybrid.internal.openHelp('intro_to_hybrid_systems') here>.

%% How to create a HybridSystem Subclass 
% In this page, we will consider, as an example,
% a bouncing ball with state $x = (x_1, x_2),$ where $h := x_1$ is the height of the
% ball and $v := x_2$ is the vertical velocity. The ball can be modeled as the
% following hybrid system: 
%
% $$ 
% \left\{\begin{array}{ll}
%     \left[\begin{array}{c} \dot x_1 \\ \dot x_2 \end{array}\right] 
%                    = \left[\begin{array}{c} x_2 \\ -\gamma \end{array}\right] 
%            & x \in C := \{ (x_1, x_2) \in R^2 \mid x_1 \geq 0 \textrm{ or } x_2 \geq 0 \}  
%       \\ \\
%     \left[\begin{array}{c} x_1^+ \\ x_2^+ \end{array}\right]
%                    = \left[\begin{array}{c} x_1 \\ -\lambda x_2 \end{array}\right]
%            &x \in D := \{ (x_1, x_2) \in R^2 \mid x_1 \leq 0,\: x_2 \leq 0 \} 
% \end{array} \right.
% $$ 
%
% where $\gamma > 0$ is the acceleration due to gravity and $\lambda \geq 0$ is the
% coefficient of restitution when the ball hits the ground. 
% 
% We define a MATLAB implementation of the bouncing ball in 
% |<matlab:open('hybrid.examples.BouncingBall')
% hybrid.examples.BouncingBall.m>|. 
% A script for running the bouncing ball example is provided at
% <matlab:open('hybrid.examples.run_bouncing_ball')
% |hybrid.examples.run_bouncing_ball|> (the prefix |hybrid.examples.| indicates the 
% <matlab:hybrid.internal.openHelp('MATLAB_packages') package namespace> that 
% contains |BouncingBall.m| and |run_bouncing_ball.m|).
% The structure of |BouncingBall.m| is as
% follows.
% 
%   classdef BouncingBall < HybridSystem
%       % Define bouncing ball system as a subclass of HybridSystem.
%       properties
%           % Define variable class properties.
%           ...
%       end
%       properties(SetAccess = immutable)  
%           % Define constant (i.e., "immutable") class properties.
%           ...
%       end
%       methods 
%           % Define functions, including definitions of f, g, C, and D.
%           ...
%       end
%   end 
% 
% In the first line, |"classdef BouncingBall  < 
% HybridSystem"| specifies that |BouncingBall| is a
% subclass of the |HybridSystem| class,
% which means it inherits the attributes of that class.
% Within MATLAB classes, |properties| blocks define 
% variables and constants that can be accessed on instances of the class. For
% |BouncingBall|, there are two |properties| blocks. The first defines variable
% variables for the system parameters $\gamma$ and $\lambda$.
% 
%   classdef BouncingBall < HybridSystem
%       properties
%           gamma = 9.8; % Acceleration due to gravity.
%           lambda = 0.9; % Coefficient of bounce restitution.
%       end
%       ...  
%   end
% 
% The second properties block defines constants that cannot be modified. The
% block attribute |SetAccess = immutable| means that the values cannot be
% changed once an object is constructed. We define two "index" constants that
% are useful for referencing components of the state vector |x|. 
% 
%   classdef BouncingBall < HybridSystem
%       ...
%       properties(SetAccess = immutable) 
%           % The index of 'height' component within the state vector 'x'. 
%           height_index = 1;
%           % The index of 'velocity' component within the state vector 'x'. 
%           velocity_index = 2;
%       end
%       ...
%   end
% 
% For more complicated systems, it is sometimes useful to define constants for a
% range of indices. For example, if  $u, v \in \mathbf{R}^{4}$ and 
% 
% $$x = \left[\begin{array}{c} u, v \end{array}\right],$$
% 
% then we could define the following immutable properties:
% 
%   v_indices = 1:4;
%   u_indices = 4 + (1:4); % These parentheses are important!
% 
% Then, we can extract |u| and |v| from |x| as 
% 
%   v = x(v_indices);
%   u = x(u_indices);
% 
% 
% Next, in |BouncingBall|, the |methods| block defines functions that
% can be called on |BouncingBall| objects. 
% Every subclass of |HybridSystem| must define the functions
% |flowMap|, |jumpMap|, |flowSetIndicator|, and |jumpSetIndicator|. 
% The indicator functions must return |1| 
% inside their respective sets and |0| otherwise.
% 
%   function xdot = flowMap(this, x, t, j)
%       % Define the flow map f.
%       % Set xdot to the value of f(x, t, j).
%       ...
%   end
%
%   function xplus = jumpMap(this, x, t, j)
%       % Define the jump map g.
%       % Set xplus to the value of g(x, t, j).
%       ...
%   end
%     
%   function inC = flowSetIndicator(this, x, t, j)
%       % Define the flow set C. 
%       % Set 'inC' to 1 if 'x' is in the flow set C and to 0 otherwise.
%       ...
%   end
% 
%   function inD = jumpSetIndicator(this, x, t, j)
%       % Define the flow set C. 
%       % Set 'inD' to 1 if 'x' is in the jump set D and to 0 otherwise.
%       ...
%   end
% 
% Notice that the first argument in each function method is |this|, which
% provides a reference to the object on which the
% function was called. 
% The object's properties are referenced within the methods using 
% |this.gamma|, |this.lambda|, etc. After the |this| argument, there must be
% one, two, or three arguments that are either |(x)|, |(x, t)|, or |(x, t, j)|, 
% as needed.
% The full class definition of |BouncingBall| is shown next.
% 
% <include>BouncingBall.m</include>
%
% An instance of the |BouncingBall| class is then created as follows:  
bb_system = hybrid.examples.BouncingBall();

%% 
% Values of the properties can be modified using dot indexing on the object:
bb_system.gamma = 3.72;
bb_system.lambda = 0.8;

%%
% For more information about writing MATLAB classes, see
% the
% <https://www.mathworks.com/help/matlab/matlab_oop/create-a-simple-class.html
% online MATLAB documentation>.

%%
% WARNING: The functions |flowMap|, |flowSetIndicator|, and |jumpSetIndicator| must be
% deterministicâ€”each time they are called for a given set of inputs 
% |(x, t, j)|, they must return the same output values.
% In other words, |flowMap|, |flowSetIndicator|, and |jumpSetIndicator| must be
% _functions_ in the mathematical sense. 
% If they depend on system parameters stored as object properties, then
% those parameters must be constant during each execution of
% |HybridSystem.solve| (described below).
% It is okay to change the system parameters
% in between calls to |solve|, but all values that change during a solution, must be
% included in the state vector |x|.  
% 
% The reason for this warning is that modifying system parameters within
% |flowMap|, |flowSetIndicator|, or |jumpSetIndicator| will produce
% unpredictable behavior because the hybrid 
% solver does not move monotonically forward in time;
% Sometimes, the solver backtracks while computing a solution to $\dot{x} = f(x),$ 
% such as when searching for the time when $x$ enters $D$ or leaves $C$.
% The |jumpMap|, on the other hand, can be
% nondeterministic, such as including random noise, without causing the same
% sort of problems because the solver never backtracks across a jump.
%  
% To protect against accidentally modifying system parameters,
% each parameter can be stored as an
% <https://www.mathworks.com/help/matlab/matlab_oop/mutable-and-immutable-properties.html immutable object property> 
% that is set when the |HybridSystem| object is constructed. 
% The value of an immutable property cannot be modified after an object is created.
% An example of how to implement an immutable property is included here:
%
%   classdef MyHybridSystem < HybridSystem
%      properties(SetAccess=immutable)
%          my_property % cannot be modified except in the constructor
%      end
%      methods
%          function this = MyHybridSystem(my_property) % Constructor
%              this.my_property = my_property; % set immutable property value.
%          end
%      end
%   end
%
% The value of |my_property| is set when a |MyHybridSystem| is constructed:
% 
%   sys = MyHybridSystem(3.14); 
%   assert(sys.my_property == 3.14)
%
% For more information about immutable properties see the MATLAB documentation
% <https://www.mathworks.com/help/matlab/matlab_oop/mutable-and-immutable-properties.html here>.

%% Asserting Conditions on Hybrid Systems
% When implementing a hybrid system, it is helpful to verify 
% that certain points are or are not in $C$ or in $D.$
% This is accomplished in |HybridSystem| with four functions: 
% |assertInC|, |assertInD|, |assertNotInC|, and |assertNotInD|.

% Define some points.
x_ball_above_ground = [1; 0];
x_ball_at_ground    = [0; 0]; % and stationary
x_ball_below_ground = [-1; -1]; % and moving down

% Check the above-ground point.
bb_system.assertInC(x_ball_above_ground);    
bb_system.assertNotInD(x_ball_above_ground);

% Check the at-ground point.
bb_system.assertInC(x_ball_at_ground); 
bb_system.assertInD(x_ball_at_ground);

% Check the below-ground point.
bb_system.assertNotInC(x_ball_below_ground); 
bb_system.assertInD(x_ball_below_ground);

%%
% In addition to checking that a given point is in the desired set, the functions 
% |assertInC|, |assertInD| check that the flow or jump map, respectively, 
% can be evaluated at the point and produces a vector with the correct dimensions.
% 
% If an assertion fails, as in following code, then an error is thrown and execution 
% is terminated (unless caught by a try-catch block):

try
    bb_system.assertInD(x_ball_above_ground) % This fails.
catch e 
    fprintf(2,'Error: %s\n', e.message);
end

%% Compute Solutions
% A numerical approximation of a solution to the hybrid system is computed by calling the |solve|
% function. The |solve| function returns 
% a |HybridSolution| object that contains information about the (approximate) solution (use 
% the properties |t|, |j|, and |x| to recover the standard output from |HyEQSolver|). 
% To compute a solution, pass the initial state and time spans to the 
% |solve| function (|solve| is defined in the |HybridSystem| class and |bb_system| is a 
% |HybridSystem| object because |BouncingBall| 
% is a subclass of |HybridSystem|). Optionally, a |HybridSolverConfig| object
% can be passed to the solver to set various configurations (see below).

x0 = [10, 0];
tspan = [0, 20];
jspan = [0, 30];
config = HybridSolverConfig('refine', 32); % Improves plot smoothness for demo.
sol = bb_system.solve(x0, tspan, jspan, config);
plotFlows(sol); % Display solution

%% 
% The use of |HybridSolverConfig| is described below, in 
% <#configuration_options "Solver Configuration Options">
% 
% The option |'refine'| for |HybridSolverConfig| causes computed ODE solutions
% to be smoothly interpolated between timesteps. 
% For documentation about plotting hybrid arcs, see 
% <matlab:hybrid.internal.openHelp('HybridPlotBuilder_demo') Plotting Hybrid Arcs>.

%% Information About Solutions
% 
% The return value of the |solve| method is a |HybridSolution| object that contains 
% information about the solution.
sol

%% 
% A description of each |HybridSolution| property is as follows:
%
% * |t|: The continuous time values of the solution's hybrid time domain.
% * |j|: The discrete time values of the solution's hybrid time domain.
% * |x|: The state vector of the solution.
% * |x0|: The initial state of the solution.
% * |xf|: The final state of the solution.
% * |flow_lengths|: the durations of each interval of flow.
% * |jump_times|: the continuous times when each jump occured.
% * |shortest_flow_length|: the length of the shortest interval of flow.
% * |total_flow_length|: the length of the entire solution in continuous time.
% * |jump_count|: the number of discrete jumps.
% * |termination_cause|: the reason that the solution terminated. 
%
% The possible values for |termination_cause| are 
% 
% * |STATE_IS_INFINITE|
% * |STATE_IS_NAN|
% * |STATE_NOT_IN_C_UNION_D|  
% * |T_REACHED_END_OF_TSPAN| 
% * |J_REACHED_END_OF_JSPAN|
% * |CANCELED|

%% Modifying Hybrid Arcs
% Often, after calculating a solution to a hybrid system, we wish to manipulate 
% the resulting data, such as evaluating a function along the solution, removing 
% some of the components, or truncating the hybrid domain. Several functions 
% to this end are included in the |HybridArc| class (|HybridSolution| is a subclass 
% of |HybridArc|, so the solutions generated by |HybridSystem.solve| are |HybridArc| 
% objects). 
% In particular, the functions are |select|, |transform|, |restrictT| and
% |restrictJ|. 
% See |<matlab:doc('HybridArc') doc('HybridArc')>| for details.

hybrid_arc = sol.select(1);                   % Pick the 1st component.
hybrid_arc = hybrid_arc.transform(@(x) -x);   % Negate the value.
hybrid_arc = hybrid_arc.restrictT([1.5, 12]); % Truncate to t-values between 4.5 and 7.
hybrid_arc = hybrid_arc.restrictJ([2, inf]);  % Truncate to j-values >= 2.

% Plot hybrid arcs
clf
hpb = HybridPlotBuilder();
hpb.color('black').legend('Original').plotFlows(sol.select(1));
hold on
hpb.color('red').legend('Modified').plotFlows(hybrid_arc)

%% 
% *Example:* Suppose we want to compute the total energy
% of the bouncing ball: 
%
% $$E(x) = \gamma x_1 + \frac{1}{2} x_2^2.$$
%
% We can map the |HybridArc| object |sol| to a new |HybridArc| with the
% |transform| function. (Note that the state dimension before ($n=2$) and after ($n=1$)
% are not the same.)
% 
clf
energy_fnc = @(x) bb_system.gamma*x(1) + 0.5*x(2)^2;
plotFlows(sol.transform(energy_fnc))
title('Total Energy of Bouncing Ball')
ylabel('Energy')

%% 
% You can also construct a |HybridArc| directly from the values of |t|, |j|, and
% |x| as follows:
t = linspace(0, 10, 100)'; % Must be a column vector
j = zeros(100, 1); 
x = t.^2;
hybrid_arc = HybridArc(t, j, x)

%%
% 
% <html><p id="configuration_options">
%   <!REPLACE_WITH_DASH_DASHTag for linking to next section. We place it here to compenesate for 
%       MATLAB's misalignment when opening links to subsections.REPLACE_WITH_DASH_DASH>
% </html>

%% Solver Configuration Options
% 
% To configure the hybrid solver, create a
% |HybridSolverConfig| object and pass it to |solve| as follows:
config = HybridSolverConfig('AbsTol', 1e-3);
bb_system.solve(x0, tspan, jspan, config);

%% 
% There are three categories of options that can be configured with
% |HybridSolverConfig|:
% 
% # Jump/Flow Priority for determining the behavior of solutions in $C \cap D$.
% # ODE solver options.
% # Hybrid solver progress updates options.
% 
% <html><h3>Jump/Flow Priority</h3></html>
% 
% By default, the hybrid solver gives precedence to jumps when the solution
% is in the intersection of the flow and jump sets. This can be changed by
% setting the |priority| to one of the (case insensitive) strings |'flow'| or
% |'jump'|. For an example for how changing the priority affects solutions, see 
% <matlab:hybrid.internal.openHelp('Help_behavior_in_C_intersection_D') Behavior in the Intersection of C and D> 
% (the linked example uses Simulink instead of MATLAB, which has an additional 
% "random" priority mode, not currently supported in the MATLAB HyEQ library). 
config.priority('flow');
config.priority('jump');
 
%%
% <html><h3>ODE Solver Options</h3></html>
% 
% The ODE solver function and solver options can be modified in |config|. 
% To set the ODE solver, pass the name of the ODE solver function name to
% the |odeSolver| function. The default is |'ode45'|. 
% For guidence in picking an ODE solver, 
% see <https://www.mathworks.com/help/matlab/math/choose-an-ode-solver.html this list>.

config.odeSolver('ode23s');

%% 
% Most of the options for the builtin MATLAB ODE solvers (described
% <matlab:doc('odeset') here>) can be set within |HybridSolverConfig|. 
% A list of supported functions is provided below.
% To set an ODE solver option, use the |odeOption| function:
config.odeOption('AbsTol', 1e-3); % Set the absolute error tolerance for each time step.

%% 
% Several commonly used options can be set by passing name-value pairs to the
% |HybridSolverConfig| constructor. The options that can be set this way are
% |'odeSolver'|, |'RelTol'|, |'AbsTol'|, |'MaxStep'|, |'Jacobian'|, and
% |'Refine'|.
config = HybridSolverConfig('odeSolver', 'ode23s', ...
                            'RelTol', 1e-3, 'AbsTol', 1e-4,  ...
                            'MaxStep', 0.5, 'Refine', 4);

% Display the options struct.
config.ode_options

%%
% Some of the ODE solver options have not been tested with the hybrid equation solver. 
% The following table lists all ODE solver options and information about whether 
% the HyEQ solver supports each. For a description of each option, see
% |<matlab:doc('odeset') doc('odeset')>.|
% 
% <html>
% <table>
%   <tr>
%     <th>ODE Option</th>
%     <th>Supported?</th>
%   </tr>
%   <tr>
%     <td>RelTol</td>
%     <td>Yes</td>
%   </tr>
%   <tr>
%     <td>AbsTol</td>
%     <td>Yes</td>
%   </tr>
%   <tr>
%     <td>NormControl</td>
%     <td>Untested</td>
%   </tr>
%   <tr>
%     <td>NonNegative</td>
%     <td>Untested</td>
%   </tr>
%   <tr>
%     <td>OutputFcn</td>
%     <td>No. Use 'progress' function.</td>
%   </tr>
%   <tr>
%     <td>OutputSel</td>
%     <td>Untested</td>
%   </tr>
%   <tr>
%     <td>Refine</td>
%     <td>Yes</td>
%   </tr>
%   <tr>
%     <td>Stats</td>
%     <td>Yes, but will print stats </br> after each interval of flow.</td>
%   </tr>
%   <tr>
%     <td>InitialStep</td>
%     <td>Untested</td>
%   </tr>
%   <tr>
%     <td>MaxStep</td>
%     <td>Yes</td>
%   </tr>
%   <tr>
%     <td>Events</td>
%     <td>No</td>
%   </tr>
%   <tr>
%     <td>Jacobian</td>
%     <td>Yes</td>
%   </tr>
%   <tr>
%     <td>JPattern</td>
%     <td>Yes</td>
%   </tr>
%   <tr>
%     <td>Vectorized</td>
%     <td>Untested, but probably won't work.</td>
%   </tr>
%   <tr>
%     <td>Mass</td>
%     <td>Untested</td>
%   </tr>
%   <tr>
%     <td>MStateDependence</td>
%     <td>Untested</td>
%   </tr>
%   <tr>
%     <td>MvPattern</td>
%     <td>Untested</td>
%   </tr>
%   <tr>
%     <td>MassSingular</td>
%     <td>Untested</td>
%   </tr>
%   <tr>
%     <td>InitialSlope </td>
%     <td>Yes, for DAEs</td>
%   </tr>
% </table>
% </html>

%%  
% <html><h3>Progress Updates</h3></html>
% 
% Computing a hybrid solution can take considerable time, so progress updates are
% displayed. Progress updates can be disabled by passing |'silent'| to
% |config.progess()|.
config.progress('silent');

% To restore the default behavior:
config.progress('popup');

%% 
% For brevity, |'silent'| can be also be passed as the first argument to the
% |HybridSolverConfig| constructor.
% 
%   HybridSolverConfig('silent', <other options>);
% 

%%
% Alternatively, |'silent'| can be passed directly to |solve| in place of
% |config|, if no other solver configurations are desired.
% 
%   bb_system.solve(x0, tspan, jspan, 'silent');

%% Concise Hybrid System Definitions
% We also provide a quicker way to create a hybrid system in-line instead of
% creating a new subclass of HybridSystem.
% This approach creates systems that are slower to solve and harder to debug, so
% use with careâ€”creating a subclass of |HybridSystem| is the recommended method
% for defining complicated systems.
system_inline = HybridSystemBuilder() ...
            .f(@(x, t) t*x) ... 
            .g(@(x) -x/2) ...
            .C(@(x) 1) ...
            .D(@(x, t, j) abs(x) >= j) ...
            .build();
sol_inline = system_inline.solve(0.5, [0, 10], [0, 10]);
%%
% The functions |f|, |g|, |C| and |D| can have 1, 2, or 3 input arguments, namely 
% |(x)|, |(x,t)|, or |(x, t, j)|.

%%
% The definition of hybrid systems can be made even more concise by passing
% function handles for |f|, |g|, |C| and |D| to the |HybridSystem| function,
% which constructs a |HybridSystem| with the given data. Again, this approach is
% slower and harder to debug, so it is not generally recommended.
f = @(x, t) t*x;
g = @(x) -x/2;
C = @(x) 1;
D = @(x, t, j) abs(x) >= j;
system_inline = HybridSystem(f, g, C, D);
##### SOURCE END #####
-->
 </body>
</html>