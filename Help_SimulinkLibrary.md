<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Introduction to the Simulink-based Hybrid Equation Simulator
   </h1>
   <!--introduction-->
   <p>
    This document describes the Simulink-based hybrid equation simulator from the Hybrid Equations Toolbox, including an introduction to the primary components. For documentation regarding cyber-physical components, see
    [[here|CPS_Components]]
    . A list of examples are available
    [[here|TOC_examples]]
    . For a description of the internal workings of Hybrid System blocks, see
    [[The Integrator System|Help_integrator_system]]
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
       Primary Components
      </a>
     </li>
     <li>
      <a href="#2">
       Deciding Whether to Use Embedded or External Functions
      </a>
     </li>
     <li>
      <a href="#3">
       How to Use a Hybrid System Block
      </a>
     </li>
     <li>
      <a href="#4">
       Writing Functions for
       <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
       ,
       <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
       ,
       <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
       , and
       <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
      </a>
     </li>
     <li>
      <a href="#5">
       Defining Function Parameters
      </a>
     </li>
     <li>
      <a href="#6">
       Variable Initialization
      </a>
     </li>
     <li>
      <a href="#7">
       Postprocessing and Plotting solutions
      </a>
     </li>
     <li>
      <a href="#8">
       Automatically Running Initialization and Postprocessing Scripts
      </a>
     </li>
    </ul>
   </div>
   <h2 id="1">
    Primary Components
   </h2>
   <p>
    The HyEQ Toolbox includes four main Simulink library blocks that allow for simulation of hybrid systems:
   </p>
   <div>
    <ul>
     <li>
      <img alt="$\mathcal{H}$" src="Help_SimulinkLibrary_eq11797507246274464710.png" style="width:12px;height:11px;"/>
      <b>
       defined with external functions
      </b>
      . For this block, the data of the system
      <img alt="$(C, f, D, g)$" src="Help_SimulinkLibrary_eq14932705583095981208.png" style="width:67px;height:15px;"/>
      are defined as MATLAB functions in plain-text
      <tt>
       .m
      </tt>
      files. This block does not support systems with inputs.
     </li>
     <li>
      <img alt="$\mathcal{H}$" src="Help_SimulinkLibrary_eq11797507246274464710.png" style="width:12px;height:11px;"/>
      <b>
       defined with external functions and inputs
      </b>
      . This block is the same as the prior one, except that it has inputs.
     </li>
     <li>
      <img alt="$\mathcal{H}$" src="Help_SimulinkLibrary_eq11797507246274464710.png" style="width:12px;height:11px;"/>
      <b>
       defined with embedded functions
      </b>
      . For this block, the data of the system
      <img alt="$(C, f, D, g)$" src="Help_SimulinkLibrary_eq14932705583095981208.png" style="width:67px;height:15px;"/>
      are defined as embedded functions that can only be edited within Simulink. This block does not support systems with inputs.
     </li>
     <li>
      <img alt="$\mathcal{H}$" src="Help_SimulinkLibrary_eq11797507246274464710.png" style="width:12px;height:11px;"/>
      <b>
       defined with embedded functions and inputs
      </b>
      . This block is the same as the prior one, except that it has inputs.
     </li>
    </ul>
   </div>
   <p>
    The following image shows these blocks in the Simulink Library Browser.
   </p>
   <p>
    <img src="images/embedded_blocks.png" style="width: 100%; max-height: 200px; object-fit: contain"/>
    <br/>
    <br/>
    <img src="images/external_blocks.png" style="width: 100%; max-height: 200px; object-fit: contain"/>
   </p>
   <p>
    Next, we see inside the Simulink blocks for simulating a hybrid system
    <img alt="$\mathcal{H}$" src="Help_SimulinkLibrary_eq11797507246274464710.png" style="width:12px;height:11px;"/>
    with inputs implemented with using
    <i>
     embedded MATLAB function blocks
    </i>
    .
   </p>
   <p>
    <img src="images/HSinput.png" style="width: 100%; max-height: 472px; object-fit: contain"/>
   </p>
   <p>
    In this implementation, four blocks are used to define the
    <i>
     data
    </i>
    of the hybrid system
    <img alt="$\mathcal{H}$" src="Help_SimulinkLibrary_eq11797507246274464710.png" style="width:12px;height:11px;"/>
    :
   </p>
   <div>
    <ul>
     <li>
      The flow map is implemented in the embedded function block
      <tt>
       flow map f
      </tt>
      . Its input is a vector with components defining the state of the system
      <img alt="$x$" src="Help_SimulinkLibrary_eq16247206711595679522.png" style="width:8px;height:7px;"/>
      , and the input
      <img alt="$u$" src="Help_SimulinkLibrary_eq15012583454694319273.png" style="width:8px;height:7px;"/>
      . Its output is the value of the flow map
      <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
      which is connected to the  input of an integrator.
     </li>
     <li>
      The flow set is implemented in the embedded function block
      <tt>
       flow set C
      </tt>
      . Its input is a vector with components
      <img alt="$x^-$" src="Help_SimulinkLibrary_eq12338889069952907847.png" style="width:15px;height:9px;"/>
      and input
      <img alt="$u$" src="Help_SimulinkLibrary_eq15012583454694319273.png" style="width:8px;height:7px;"/>
      of the
      <i>
       Integrator system
      </i>
      . Its output is equal to
      <img alt="$1$" src="Help_SimulinkLibrary_eq02136768035765927026.png" style="width:6px;height:10px;"/>
      if the state belongs to the set
      <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
      or equal to
      <img alt="$0$" src="Help_SimulinkLibrary_eq11318174275339748612.png" style="width:6px;height:10px;"/>
      otherwise. The minus notation denotes the previous value of the variables (before integration). The value
      <img alt="$x^-$" src="Help_SimulinkLibrary_eq12338889069952907847.png" style="width:15px;height:9px;"/>
      is obtained from the state port of the integrator.
     </li>
     <li>
      The jump map is implemented in the embedded function block
      <tt>
       jump map g
      </tt>
      . Its input is a vector with components
      <img alt="$x^-$" src="Help_SimulinkLibrary_eq12338889069952907847.png" style="width:15px;height:9px;"/>
      and input
      <img alt="$u$" src="Help_SimulinkLibrary_eq15012583454694319273.png" style="width:8px;height:7px;"/>
      of the
      <i>
       Integrator system
      </i>
      . Its output is the value of the jump map
      <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
      .
     </li>
     <li>
      The jump set is implemented in the embedded function block
      <tt>
       jump set D
      </tt>
      . Its input is a vector with components
      <img alt="$x^-$" src="Help_SimulinkLibrary_eq12338889069952907847.png" style="width:15px;height:9px;"/>
      and input
      <img alt="$u$" src="Help_SimulinkLibrary_eq15012583454694319273.png" style="width:8px;height:7px;"/>
      of the
      <i>
       Integrator system
      </i>
      . Its output is equal to
      <img alt="$1$" src="Help_SimulinkLibrary_eq02136768035765927026.png" style="width:6px;height:10px;"/>
      if the state belongs to
      <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
      or equal to
      <img alt="$0$" src="Help_SimulinkLibrary_eq11318174275339748612.png" style="width:6px;height:10px;"/>
      otherwise.
     </li>
    </ul>
   </div>
   <h2 id="2">
    Deciding Whether to Use Embedded or External Functions
   </h2>
   <p>
    Prior to v3.0, only hybrid systems with embedded function blocks could be used to model systems with inputs, but now external functions can be used for systems with inputs as well. Thus, embedded vs. external functions are interchangable in terms of the types of systems they can model. There are other benefits and limitations to each, however.
   </p>
   <p>
    External functions have the benefits that the functions are stored in plaintext
    <tt>
     .m
    </tt>
    files, so they can be easily tracked with source control managagment software, such as Git. They can also be resused without modification when using the HyEQ MATLAB library.
   </p>
   <p>
    Embedded functions, on the other hand, result in the entire Simulink model being self-contained in a single file. Simulations may also be somewhat faster and can be compiled and deployed to embedded systems. The code used in an embedded function is restricted to
    <a href="https://www.mathworks.com/help/simulink/ug/matlab-language-features-supported-for-code-generation.html">
     MATLAB Language Features Supported for C/C++ Code Generation
    </a>
    .
   </p>
   <h2 id="3">
    How to Use a Hybrid System Block
   </h2>
   <p>
    To add a Hybrid System to a Simulink model:
   </p>
   <div>
    <ol>
     <li>
      Open the Simulink Library Browser and select "Hybrid Equations Toolbox" from the list of toolboxs and drag the desired block into your model.
     </li>
     <li>
      Double-click on the Hybrid System block to open a dialog box. Fill each field with either your desired value or a variable that you define in the initialization script.
     </li>
     <li>
      Define the functions for
      <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
      ,
      <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
      ,
      <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
      , and
      <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
      for the hybrid system. The process for specifying the functions are different for embedded vs. external functions, so we describe each approach below.
     </li>
     <li>
      Connect the intputs and outputs as desired. For Hybrid System blocks with inputs, there are two state outputs
      <img alt="$x$" src="Help_SimulinkLibrary_eq16247206711595679522.png" style="width:8px;height:7px;"/>
      and
      <img alt="$x^-$" src="Help_SimulinkLibrary_eq12338889069952907847.png" style="width:15px;height:9px;"/>
      . Most of the time, you should use the
      <img alt="$x$" src="Help_SimulinkLibrary_eq16247206711595679522.png" style="width:8px;height:7px;"/>
      output, as it is the current state of the Hybrid Subsystem block. Sometimes, however, when you have a closed loop system, Simulink warns of an "&lt;https://www.mathworks.com/help/simulink/ug/algebraic-loops.html Alegbraic Loop&gt;" error. This means that there is a dependency loop that must be resolved. To fix it, switch from using the
      <img alt="$x$" src="Help_SimulinkLibrary_eq16247206711595679522.png" style="width:8px;height:7px;"/>
      output to the
      <img alt="$x^-$" src="Help_SimulinkLibrary_eq12338889069952907847.png" style="width:15px;height:9px;"/>
      output somewhere in the loop (changing a single connection is sufficient). The
      <img alt="$x^-$" src="Help_SimulinkLibrary_eq12338889069952907847.png" style="width:15px;height:9px;"/>
      output is delayed by one integration step behind
      <img alt="$x$" src="Help_SimulinkLibrary_eq16247206711595679522.png" style="width:8px;height:7px;"/>
      , thereby breaking the dependency loop.
     </li>
     <li>
      When a HyEQ block is added to a Simulink model, several things are changed in the model. In particular, solver settings are changed such that the relative tolerance is a variable named
      <tt>
       RelTol
      </tt>
      , the maximum step is
      <tt>
       MaxStep
      </tt>
      , and the simulation stop time is
      <tt>
       T
      </tt>
      . You must define
      <tt>
       RelTol
      </tt>
      ,
      <tt>
       MaxStep
      </tt>
      , and
      <tt>
       T
      </tt>
      prior to running the Simulink model (e.g., in an initialization script, as described below).
     </li>
    </ol>
   </div>
   <p>
    <b>
     How to define
     <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
     ,
     <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
     ,
     <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
     , and
     <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
     in hybrid systems with external functions
    </b>
    . To specify
    <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
    ,
    <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
    ,
    <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    , and
    <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    for a hybrid system with external functions block, create four MATLAB function files (.m extensions) that are either on the MATLAB path or in the working directory from which you will run the Simulink model. (Using
    <a href="https://www.mathworks.com/help/matlab/matlab_oop/scoping-classes-with-packages.html">
     packages
    </a>
    can help prevent name conflicts.) Then, enter the name of each function preceded by an @ sign in the corresponding field in the mask dialog. For example, if the flow map function is placed in a function file name
    <tt>
     f.m
    </tt>
    , then the Flow Map field in the mask dialog should contain
    <tt>
     "@f"
    </tt>
    (without quotation marks).
   </p>
   <p>
    As an alternative to creating function files, you can write
    <a href="https://www.mathworks.com/help/matlab/matlab_prog/anonymous-functions.html">
     anonymous functions
    </a>
    , such as
   </p>
   <pre>  @(x, u, parameters) parameters.A*x + parameters.B*u</pre>
   <p>
    directly into any of the
    <i>
     function handle
    </i>
    fields in the mask dialog.
   </p>
   <p>
    <b>
     How to define
     <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
     ,
     <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
     ,
     <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
     , and
     <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
     in hybrid systems with embedded functions
    </b>
    . To specify
    <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
    ,
    <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
    ,
    <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    , and
    <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    for a Hybrid System with Embedded Functions block, "Look inside" the block mask by either clicking the down arrow in the lower-left corner or selecting "Mask" &gt; "Look Under Mask" from the context menu. Double-click on each MATLAB Function block to edit the respective functions. (There's nothing "magic" about the MATLAB function blocks. If desired, these blocks can be replaced with any other Simulink blocks that have the correct input and output dimensions.)
   </p>
   <h2 id="4">
    Writing Functions for
    <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
    ,
    <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
    ,
    <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    , and
    <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
   </h2>
   <p>
    Regardless of whether you are using a Hybrid System block with embedded or external functions, the definitions of
    <img alt="$f$" src="Help_SimulinkLibrary_eq02527148203711597490.png" style="width:8px;height:14px;"/>
    ,
    <img alt="$g$" src="Help_SimulinkLibrary_eq08202502916237421757.png" style="width:7px;height:10px;"/>
    ,
    <img alt="$C$" src="Help_SimulinkLibrary_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    , and
    <img alt="$D$" src="Help_SimulinkLibrary_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    follow the same form. When creating a system without inputs, each function must take two input arguments: the state "x" and parameters object "parameters". (The "parameters" argument is described later.) When creating a system with inputs, each function must, instead, have three input arguments: the state "x", the input "u", and a parameter object "parameters".
   </p>
   <p>
    For both systems with and without inputs, each function must have a single output argument. For
    <tt>
     f
    </tt>
    and
    <tt>
     g
    </tt>
    , the output is a column vector that matches the size of "x". For
    <tt>
     C
    </tt>
    and
    <tt>
     D
    </tt>
    , the output is scalar that takes values in
    <img alt="$\{\texttt{0}, \texttt{1}\}$" src="Help_SimulinkLibrary_eq13760177173225962098.png" style="width:35px;height:15px;"/>
    .
   </p>
   <p>
    Thus, example function signatures for systems without inputs are as follow:
   </p>
   <pre class="language-matlab"><span class="keyword">function</span> xdot = f(x, parameters)
<span class="keyword">function</span> inC = C(x, parameters)
<span class="keyword">function</span> xplus = g(x, parameters)
<span class="keyword">function</span> inD = D(x, parameters)
</pre>
   <p>
    For systems with inputs, the following function signatures can be used:
   </p>
   <pre class="language-matlab"><span class="keyword">function</span> xdot = f(x, u, parameters)
<span class="keyword">function</span> inC = C(x, u, parameters)
<span class="keyword">function</span> xplus = g(x, u, parameters)
<span class="keyword">function</span> inD = D(x, u, parameters)
</pre>
   <p>
    The names of the functions and arguments can be modified when using external functions, but for embedded functions the input arguments must match those given above (unless the names of the data signals are renamed in the
    <b>
     Ports and Data Manager
    </b>
    ).
   </p>
   <h2 id="5">
    Defining Function Parameters
   </h2>
   <p>
    Often, in addition to the state and input, the values return by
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
    , and
    <tt>
     D
    </tt>
    will depend on some constants. For example, the flow map of the bouncing ball depends on the rate of acceleration due to gravity. One could simply define
   </p>
   <pre>  g = -9.8;</pre>
   <p>
    within the function, but this is bad practice. What will you do, for instance, if you want to sometimes simulate a bouncing ball on the Moon instead, where gravity is weaker? You would need to modify the function each time you change
    <tt>
     g
    </tt>
    . To avoid this, a
    <tt>
     parameters
    </tt>
    object, defined by the user, is given as the last input argument for each function. The
    <tt>
     parameters
    </tt>
    object can be any type of MATLAB object (e.g., an array or object), but the recommended approach is to use a
    <tt>
     <a href="matlab:doc('struct')">
      struct
     </a>
    </tt>
    because it allows new parameters to be added easily and makes the code easy to read. In an initialization script, a
    <tt>
     parameters
    </tt>
    struct can be created as follows:
   </p>
   <pre class="language-matlab">parameters = struct();
parameters.A = [0, 1; 0, 0];
parameters.B = [0; 1];
parameters.optimizer = <span class="string">'BFGS'</span>; <span class="comment">% Nonnumeric values are OK.</span>
</pre>
   <p>
    The
    <tt>
     parameters
    </tt>
    struct is passed to a hybrid system block by entering the name of the variable in the "Parameters" field of the mask dialog.
   </p>
   <p>
    Then, within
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
    , and
    <tt>
     D
    </tt>
    , parameters are accessed via the last input argument, as shown below.
   </p>
   <pre class="language-matlab"><span class="keyword">function</span> xdot = f(x, u, parameters)
    <span class="comment">% Flow map</span>
    A = parameters.A;
    B = parameters.B;
    xdot = A*x + B*u;
<span class="keyword">end</span>
</pre>
   <p>
    The last input argument
    <tt>
     parameters
    </tt>
    must be present (even if it is unused). For embedded functions, its name must be "parameters" (MATLAB may suggest replacing it with "~" if it is unused, but this will cause an error).
   </p>
   <p>
    <b>
     WARNING:
    </b>
    The
    <tt>
     parameters
    </tt>
    object should be constant while simulating a hybrid system. Modifying
    <tt>
     parameters
    </tt>
    within
    <tt>
     f
    </tt>
    ,
    <tt>
     g
    </tt>
    , etc., could produce unpredictable behavior because the hybrid solver sometimes backtracks in time (e.g., when searching for the time when a jump occurs). Therefore, all values that change during a solution must be included in the state vector
    <tt>
     x
    </tt>
    .
   </p>
   <h2 id="6">
    Variable Initialization
   </h2>
   <p>
    Before a Simulink model is run, all variables referenced in block parameters or the model configuration parameters must be defined in the MATLAB workspace. This can be done by entering the variables one-by-one in the MATLAB command window, but for the sake of quickly, easily, and accurately reproducing results, it is best to put the variable definitions into an initialization script. In this documentation we refer to the initialzation script as
    <tt>
     initialize.m
    </tt>
    .
   </p>
   <p>
    Within
    <tt>
     initialize.m
    </tt>
    , it is typically necessary to define the following:
   </p>
   <div>
    <ul>
     <li>
      Initial conditions (e.g.,
      <tt>
       x0
      </tt>
      ,
      <tt>
       z0
      </tt>
      , etc.)
     </li>
     <li>
      Parameter objects, as described above
     </li>
     <li>
      The maximum flow time
      <tt>
       T
      </tt>
     </li>
     <li>
      The maximum number of jumps
      <tt>
       J
      </tt>
     </li>
     <li>
      The relative error tolerance
      <tt>
       RelTol
      </tt>
     </li>
     <li>
      The maximum integration step size
      <tt>
       MaxStep
      </tt>
      .
     </li>
    </ul>
   </div>
   <p>
    The following initialization script is used for the
    [[bouncing ball model|Example_1_2]]
    .
   </p>
   <pre class="language-matlab">
<span class="comment">% Initialization script for Bouncing Ball example.</span>

<span class="comment">% Initial conditions</span>
x0 = [1; 0];
          
<span class="comment">% Physical variables</span>
parameters = struct();
parameters.gamma = -9.81; <span class="comment">% Acceleration due to gravity.</span>
parameters.lambda = 0.9;  <span class="comment">% Coefficient of restitution.</span>

<span class="comment">% Simulation horizon</span>
T = 10;
J = 30;                                                       
                                                                        
<span class="comment">% Solver tolerances</span>
RelTol = 1e-6;
MaxStep = 1e-2;

</pre>
   <p>
    We define the values of
    <tt>
     RelTol
    </tt>
    and
    <tt>
     MaxStep
    </tt>
    because the default integration settings do not always produce simulations with the desired accuracy or speed. See
    <a href="https://www.mathworks.com/help/matlab/ref/odeset.html#namevaluepairarguments">
     odeset
    </a>
    for a description of
    <tt>
     RelTol
    </tt>
    ,
    <tt>
     MaxStep
    </tt>
    , and other solver settings. These parameters can have significant effects on the speed and accuracy of solutions. To modify other solver settings, open
    <tt>
     Modeling&gt;Model Settings&gt;Solver
    </tt>
    .
   </p>
   <p>
    The name
    <tt>
     T
    </tt>
    should be used for the maximum flow time because the simulation stop time is automatically set to
    <tt>
     T
    </tt>
    whenever a HyEQ block is added to a model. Other variables names, however, such as
    <tt>
     x0
    </tt>
    ,
    <tt>
     J
    </tt>
    , and
    <tt>
     parameters
    </tt>
    , can be changed on a block-by-block basis so long as the names are consistent between the fields in the block mask dialogs and in the initialization script.
   </p>
   <p>
    After initialization, the simulation is run by clicking the run button or selecting
    <tt>
     Simulation&gt;Start
    </tt>
    .
   </p>
   <h2 id="7">
    Postprocessing and Plotting solutions
   </h2>
   <p>
    Similarly to the initialization script, a postprocessing script, which we will call
    <tt>
     postprocess.m
    </tt>
    , here, is used to generate plots of solutions after the simulation is run. Below is an example of
    <tt>
     postprocess.m
    </tt>
    for the bouncing ball example. The functions used to generate the plots are described in
    [[Creating plots with HybridPlotBuilder|HybridPlotBuilder_demo]]
    .
   </p>
   <pre class="language-matlab">
<span class="comment">%% Postprocessing script for Bouncing Ball example.</span>

<span class="comment">% Construct a HybridArc object from (t, j, x) computed by Simulink so that</span>
<span class="comment">% we can use the plotting tools associated with HybridArcs, namely</span>
<span class="comment">% HybridPlotBuilder.</span>
sol = HybridArc(t, j, x);

<span class="comment">% Plot the solution vs. t.</span>
figure(1)
clf
plotFlows(sol)

<span class="comment">% Plot the solution in the phase plane.</span>
figure(2)
clf
plotPhase(sol)
grid <span class="string">on</span>

<span class="comment">% Plot the first component of the solution vs. t and j.</span>
figure(3)
clf
plotHybrid(sol.select(1))     
grid <span class="string">on</span>
view(37.5,30)

</pre>
   <h2 id="8">
    Automatically Running Initialization and Postprocessing Scripts
   </h2>
   <p>
    The scripts
    <tt>
     initialize.m
    </tt>
    and
    <tt>
     postprocess.m
    </tt>
    , described above, can be run manually in the MATLAB editor or command window, but to run them automatically use
    <i>
     model callbacks
    </i>
    . To setup model callbacks, open the Simulink Library Browser and navigate to Hybrid Equations Toolbox &gt; Other.
   </p>
   <p>
    <img src="images/set_callback_blocks.png" style="width: 100%; max-height: 140px; object-fit: contain"/>
   </p>
   <p>
    Then, drag the "Set Initialization Script" and "Set Post-Processing Script" blocks to your model and double click on them. A file selection dialog will open that allows you to select a MATLAB .m script file to use in the callback. After a callback script is set, the "Set Initialization Script" and "Set Post-Processing Script" blocks can be deleted from your model.
   </p>
   <p>
    To define model callbacks manually or remove existing callbacks:
   </p>
   <div>
    <ol>
     <li>
      open the "Modeling" tab in Simulink
     </li>
     <li>
      open the "Modeling Setup" menu
     </li>
     <li>
      open "Model Properties"
     </li>
     <li>
      open the "Callbacks" tab.
     </li>
    </ol>
   </div>
   <p>
    Use the
    <tt>
     InitFcn
    </tt>
    callback to specify code to run before the Simulink model starts and
    <tt>
     StopFcn
    </tt>
    to specify code to run after the model finishes. Typically, the
    <tt>
     InitFcn
    </tt>
    callback contains code that calls an initialization script, such as
   </p>
   <pre class="language-matlab">initialize;
</pre>
   <p>
    and the
    <tt>
     StopFcn
    </tt>
    callback calls a post-processing script, such as
   </p>
   <pre class="language-matlab">postprocess;
</pre>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Introduction to the Simulink-based Hybrid Equation Simulator
% This document describes the Simulink-based hybrid
% equation simulator from the Hybrid Equations Toolbox, including an introduction
% to the primary components. 
% For documentation regarding cyber-physical components, see 
% <matlab:hybrid.internal.openHelp('CPS_Components') here>. A list of examples are
% available <matlab:hybrid.internal.openHelp('TOC_examples') here>. For a
% description of the internal workings of Hybrid System blocks, see
% <matlab:hybrid.internal.openHelp('Help_integrator_system') The Integrator System>.

%% Primary Components
% The HyEQ Toolbox includes four main Simulink library blocks that allow for
% simulation of hybrid systems:
% 
% * $\mathcal{H}$ *defined with external functions*. For this block, the data of
% the system $(C, f, D, g)$ are defined as MATLAB functions in plain-text |.m|
% files. This block does not support systems with inputs.
% * $\mathcal{H}$ *defined with external functions and inputs*. 
% This block is the same as the prior one, except that it has inputs.
% * $\mathcal{H}$ *defined with embedded functions*. For this block, the data of
% the system $(C, f, D, g)$ are defined as embedded functions that can only be
% edited within Simulink. This block does not support systems with inputs. 
% * $\mathcal{H}$ *defined with embedded functions and inputs*. This block is the
% same as the prior one, except that it has inputs.
% 
% The following image shows these blocks in the Simulink Library Browser.
% 
% <html> 
% <img src="images/embedded_blocks.png"  style='width: 100%; max-height: 200px; object-fit: contain'> 
% <br><br>
% <img src="images/external_blocks.png"  style='width: 100%; max-height: 200px; object-fit: contain'> 
% </html>
% 
% Next, we see inside the Simulink blocks for simulating 
% a hybrid system $\mathcal{H}$ with inputs implemented with using _embedded
% MATLAB function blocks_.  
% 
% <html> 
% <img src="images/HSinput.png"  style='width: 100%; max-height: 472px; object-fit: contain'>
% </html>
% 
% In this implementation, four blocks are used to define the _data_ 
% of the hybrid system $\mathcal{H}$:
%
% * The flow map is implemented in the embedded function block |flow map f|. 
% Its input is a vector with components defining the state of the system $x$,
% and the input $u$. Its output is the value of the flow map $f$ which is
% connected to the  input of an integrator. 
% * The flow set is implemented in the embedded function block |flow set C|. Its
% input is a vector with components $x^-$ and 
% input $u$ of the _Integrator system_.  
% Its output is equal to $1$ if the state belongs to the set $C$ or equal to $0$ otherwise.
% The minus notation denotes the previous value of the variables (before integration). 
% The value $x^-$ is obtained from the state port of the integrator.
% * The jump map is implemented in the embedded function block |jump map g|. Its
% input is a vector with components $x^-$ and 
% input $u$ of the _Integrator system_.  
% Its output is the value of the jump map $g$.
% * The jump set is implemented in the embedded function block |jump set D|. Its
% input is a vector with components $x^-$ and 
% input $u$ of the _Integrator system_.  
% Its output is equal to $1$ if the state belongs to $D$ or equal to $0$ otherwise.

%% Deciding Whether to Use Embedded or External Functions
% Prior to v3.0, only hybrid systems with embedded function blocks could be used
% to model systems with inputs, but now external functions can be used for
% systems with inputs as well. 
% Thus, embedded vs. external functions are interchangable in terms of the types
% of systems they can model. 
% There are other benefits and limitations to each, however.
% 
% External functions have the benefits that the functions are stored
% in plaintext |.m| files, so they can be easily tracked with source control
% managagment software, such as Git. They can also be resused without
% modification when using the HyEQ MATLAB library. 
% 
% Embedded functions, on the other hand, result in the
% entire Simulink model being self-contained in a single file. 
% Simulations may also
% be somewhat faster and can be compiled and deployed to embedded
% systems. The code used in an embedded function is restricted to 
% <https://www.mathworks.com/help/simulink/ug/matlab-language-features-supported-for-code-generation.html 
% MATLAB Language Features Supported for C/C++ Code Generation>.

%% How to Use a Hybrid System Block
% To add a Hybrid System to a Simulink model:
% 
% # Open the Simulink Library Browser and select "Hybrid Equations Toolbox"
% from the list of toolboxs and drag the desired block into your model.
% # Double-click on the Hybrid System block to open a dialog box. Fill each
% field with either your desired value or a variable that you define in the
% initialization script.
% # Define the functions for $f$, $g$, $C$, and $D$ for the hybrid system. 
% The process for specifying the functions are different for
% embedded vs. external functions, so we describe each approach below.
% # Connect the intputs and outputs as desired. For Hybrid System blocks with inputs, there
% are two state outputs $x$ and $x^-$. Most of the time, you should use the $x$
% output, as it is the current state of the Hybrid Subsystem block. Sometimes,
% however, when you have a closed loop system, Simulink warns of an "<https://www.mathworks.com/help/simulink/ug/algebraic-loops.html Alegbraic
% Loop>" error. This means that there is a dependency loop that must be resolved.
% To fix it, switch from using the $x$ output to the $x^-$ output somewhere in
% the loop (changing a single connection is sufficient). The $x^-$ output is delayed by one
% integration step behind $x$, thereby breaking the dependency loop.
% # When a HyEQ block is added to a Simulink model, several things are changed in
% the model. In particular, solver settings are changed such that the relative
% tolerance is a variable named |RelTol|, the maximum step is |MaxStep|, and the
% simulation stop time is |T|. You must define |RelTol|, |MaxStep|, and |T|
% prior to running the Simulink model (e.g., in an initialization script, as
% described below).
% 
% *How to define $f$, $g$, $C$, and $D$ in hybrid systems with external
% functions*. 
% To specify $f$, $g$, $C$, and $D$ for a hybrid system with external functions
% block, create four MATLAB function files (.m extensions) that are either on
% the MATLAB path or in the working directory from which you will run the
% Simulink model. (Using
% <https://www.mathworks.com/help/matlab/matlab_oop/scoping-classes-with-packages.html
% packages> can help prevent name conflicts.) 
% Then, enter the name of each function preceded by an @ sign in the
% corresponding field in the mask dialog.
% For example, if the flow map function
% is placed in a function file name |f.m|, then the Flow Map field in the mask
% dialog should contain |"@f"| (without quotation marks). 
% 
% As an alternative to creating function files, you can write 
% <https://www.mathworks.com/help/matlab/matlab_prog/anonymous-functions.html 
% anonymous functions>, such as
% 
%    @(x, u, parameters) parameters.A*x + parameters.B*u
% 
% directly into any of the _function handle_ fields in the mask dialog. 
%  
% *How to define $f$, $g$, $C$, and $D$ in hybrid systems with embedded
% functions*. 
% To specify $f$, $g$, $C$, and $D$ for a Hybrid System with Embedded Functions
% block, "Look inside" the block mask by either 
% clicking the down arrow in the lower-left corner or selecting "Mask" > "Look
% Under Mask" from the context menu. Double-click on each MATLAB Function block
% to edit the respective functions. 
% (There's nothing "magic" about the MATLAB function blocks. 
% If desired, these blocks can be replaced with any other Simulink blocks that
% have the correct input and output dimensions.)

%% Writing Functions for $f$, $g$, $C$, and $D$
% Regardless of whether you are using a Hybrid System block with embedded or
% external functions, the definitions of $f$, $g$, $C$, and $D$ follow the same form. 
% When creating a system without inputs, each function must take two input
% arguments: the state "x" and parameters object "parameters". (The "parameters"
% argument is described later.)
% When creating a system with inputs, each function must, instead, have three input
% arguments: the state "x", the input "u", and a parameter object "parameters". 
% 
% For both systems with and without inputs, each function must have a single output argument.
% For |f| and |g|, the output is a column vector that matches the size of "x".
% For |C| and |D|, the output is scalar that takes values in 
% $\{\texttt{0}, \texttt{1}\}$.
% 
% Thus, example function signatures for systems without inputs are as follow:
% 
%   function xdot = f(x, parameters)
%   function inC = C(x, parameters)
%   function xplus = g(x, parameters)
%   function inD = D(x, parameters)
% 
% For systems with inputs, the following function signatures can be used:
% 
%   function xdot = f(x, u, parameters)
%   function inC = C(x, u, parameters)
%   function xplus = g(x, u, parameters)
%   function inD = D(x, u, parameters)
% 
% The names of the functions and arguments can be modified when using external
% functions, but for embedded functions the input arguments must match those
% given above (unless the names of the data signals are renamed in the *Ports
% and Data Manager*).

%% Defining Function Parameters
% Often, in addition to the state
% and input, the values return by |f|, |g|, |C|, and |D| will depend on some constants. 
% For example, the flow map of the bouncing ball depends on the rate of
% acceleration due to gravity. One could simply define 
% 
%    g = -9.8;
% 
% within the
% function, but this is bad practice. What will you do, for instance, if you
% want to sometimes simulate a 
% bouncing ball on the Moon instead, where gravity is weaker? 
% You would need to modify the function each
% time you change |g|. To avoid this, a |parameters| object, defined
% by the user, is given as the last input argument for each function. The |parameters| 
% object can be any type of MATLAB object (e.g., an array or object), but the recommended
% approach is to use a |<matlab:doc('struct') struct>| because it allows new
% parameters to be added easily and makes the code easy to read. 
% In an initialization script, a |parameters| struct can be
% created as follows: 
% 
%   parameters = struct();
%   parameters.A = [0, 1; 0, 0];
%   parameters.B = [0; 1];
%   parameters.optimizer = 'BFGS'; % Nonnumeric values are OK.
% 
% The |parameters| struct is passed to a hybrid system block by entering the name of the variable in the
% "Parameters" field of the mask dialog.
% 
% Then, within |f|, |g|, |C|, and |D|, parameters are accessed via the
% last input argument, as shown below. 
% 
%   function xdot = f(x, u, parameters)
%       % Flow map
%       A = parameters.A;
%       B = parameters.B;
%       xdot = A*x + B*u;
%   end
% 
% The last input argument |parameters| must be present (even if it is unused).
% For embedded functions, its name must be "parameters" 
% (MATLAB may suggest replacing it with "~" if it is unused, but this will cause an error). 
% 
% *WARNING:* The |parameters| object should be constant while simulating a hybrid system. 
% Modifying |parameters| within |f|, |g|, etc., 
% could produce unpredictable behavior because the hybrid
% solver sometimes backtracks in time (e.g., when searching for the time
% when a jump occurs). Therefore, all values that change during a solution must
% be included in the state vector |x|.

%% Variable Initialization
% Before a Simulink model is run, all variables referenced in block parameters
% or the model configuration parameters must be defined in the MATLAB
% workspace. This can be done by entering the variables one-by-one in the MATLAB
% command window, but for the sake of quickly, easily, and accurately reproducing 
% results, it is best to put the variable definitions into an initialization
% script. In this documentation we refer to the initialzation script as
% |initialize.m|.
% 
% Within |initialize.m|, it is typically necessary to define the following:
% 
% * Initial conditions (e.g., |x0|, |z0|, etc.)
% * Parameter objects, as described above
% * The maximum flow time |T|
% * The maximum number of jumps |J|
% * The relative error tolerance |RelTol|
% * The maximum integration step size |MaxStep|.
% 
% The following initialization script is used for the
% <matlab:hybrid.internal.openHelp('Example_1_2') bouncing ball model>.
% 
% <include>src/Matlab2tex_1_2/initialize.m</include>
% 
% We define the values of |RelTol| and |MaxStep| because the default integration
% settings do not always produce simulations with the 
% desired accuracy or speed.
% See
% <https://www.mathworks.com/help/matlab/ref/odeset.html#namevaluepairarguments
% odeset> for a description of |RelTol|, |MaxStep|, and other solver settings.
% These parameters can have significant effects on the speed and accuracy of solutions.
% To modify other solver settings, open
% |Modeling>Model Settings>Solver|.
% 
% The name |T| should be used for the maximum flow time because the simulation
% stop time is automatically set to |T| whenever a HyEQ block is added to a
% model. Other variables names, however, such as |x0|, |J|, and |parameters|,
% can be changed on a block-by-block basis so
% long as the names are consistent between the fields in the block mask dialogs
% and in the initialization script.  
% 
% After initialization, the simulation is run by clicking the run button 
% or selecting |Simulation>Start|.


%% Postprocessing and Plotting solutions
% Similarly to the initialization script, a postprocessing script, which we will call |postprocess.m|, here,
% is used to generate plots of solutions after the simulation is run.  
% Below is an example of |postprocess.m| for the bouncing ball example. 
% The functions used to generate the plots are described in
% <matlab:hybrid.internal.openHelp('HybridPlotBuilder_demo') 
%   Creating plots with HybridPlotBuilder>.
% 
% <include>src/Matlab2tex_1_2/postprocess.m</include>

%% Automatically Running Initialization and Postprocessing Scripts
% The scripts |initialize.m| and |postprocess.m|, described above, can be run
% manually in the MATLAB editor or command window, but to run them automatically
% use _model callbacks_. To setup model callbacks, open the Simulink
% Library Browser and navigate to Hybrid Equations Toolbox > Other.
% 
% <html> 
% <img src="images/set_callback_blocks.png"  style='width: 100%; max-height: 140px; object-fit: contain'> 
% </html>
% 
% Then, drag the "Set Initialization
% Script" and "Set Post-Processing Script" blocks to your model and double
% click on them. A file selection dialog will open that allows you
% to select a MATLAB .m script file to use in the callback. After a callback
% script is set, the "Set Initialization
% Script" and "Set Post-Processing Script" blocks can be deleted from your model.
% 
% To define model callbacks manually or remove existing callbacks:
% 
% # open the "Modeling" tab in Simulink
% # open the "Modeling Setup" menu
% # open "Model Properties" 
% # open the "Callbacks" tab. 
% 
% Use the |InitFcn| callback to specify
% code to run before the Simulink model starts and |StopFcn| to specify code to
% run after the model finishes. Typically, the |InitFcn| callback contains
% code that calls an initialization script, such as
% 
%   initialize;
% 
% and the |StopFcn| callback calls a post-processing script, such as
% 
%   postprocess;
% 

##### SOURCE END #####
-->
 </body>
</html>