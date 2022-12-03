<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Example Hybrid System with Embedded Functions (Bouncing Ball with Input)
   </h1>
   <!--introduction-->
   <p>
    In this example, a ball bouncing on a moving platform is modeled in Simulink as a hybrid system with an input, where the input determines the height of the platform.
   </p>
   <!--/introduction-->
   <h2>
    Contents
   </h2>
   <div>
    <ul>
     <li>
      <a href="#2">
       Mathematical Model
      </a>
     </li>
     <li>
      <a href="#3">
       Steps to Run Model
      </a>
     </li>
     <li>
      <a href="#4">
       Simulink Model
      </a>
     </li>
     <li>
      <a href="#7">
       Alternative Simulink Model
      </a>
     </li>
     <li>
      <a href="#8">
       Example Output
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the
    [[package|MATLAB_packages]]
    <tt>
     hybrid.examples.bouncing_ball_with_input
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.bouncing_ball_with_input.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.bouncing_ball_with_input.ball_with_input">
       ball_with_input.slx
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.bouncing_ball_with_input.ball_with_input2">
       ball_with_input2.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.bouncing_ball_with_input.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+bouncing_ball_with_input'))">
     <tt>
      Examples\+hybrid\+examples\bouncing_ball_with_input
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    The bouncing ball system on a moving platform is modeled as a hybrid system with the following data:
   </p>
   <p>
    <img alt="$$\left\{\begin{array}{ll}
f(x,u):=\left[\begin{array}{c}
   x_{2} \\
 -\gamma
 \end{array}\right],
   &amp; C := \{ (x,u) \in \mathbf{R}^{2} \times \mathbf{R} \mid x_{1} \geq u \}
   \\ \\
g(x,u):=\left[ \begin{array}{c}
                   u \\ -\lambda x_{2}
               \end{array}\right],
   &amp; D: = \{ (x,u) \in \mathbf{R}^{2} \times \mathbf{R} \mid x_{1} \leq u, \
  x_{2} \leq 0\}
\end{array}\right.$$" src="Help_bouncing_ball_with_input_eq14086797660091059268.png" style="width:428px;height:89px;"/>
   </p>
   <p>
    where
    <img alt="$\gamma &gt;0$" src="Help_bouncing_ball_with_input_eq17987152713756798170.png" style="width:35px;height:14px;"/>
    is the acceleration due to gravity,
    <img alt="$u$" src="Help_bouncing_ball_with_input_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    is the height of the platform given as an input, and
    <img alt="$\lambda \in [0,1)$" src="Help_bouncing_ball_with_input_eq02611525270196218250.png" style="width:56px;height:15px;"/>
    is the coefficient of restitution.
   </p>
   <h2 id="3">
    Steps to Run Model
   </h2>
   <p>
    The following procedure is used to simulate this example using the model in the file
    <tt>
     Example_1_3.slx
    </tt>
    :
   </p>
   <div>
    <ol>
     <li>
      Open
      <a href="matlab:hybrid.examples.bouncing_ball_with_input.ball_with_input">
       <tt>
        hybrid.examples.bouncing_ball_with_input.ball_with_input.slx
       </tt>
      </a>
      in Simulink.
     </li>
     <li>
      In Simulink, double click the block "Double Click to Initialize" to
      <a href="matlab:open('hybrid.examples.bouncing_ball_with_input.initialize')">
       <tt>
        initialize variables
       </tt>
      </a>
      (parameters, initial values, etc.).
     </li>
     <li>
      Start the simulation by clicking the "Run" button. Let the simulation finish.
     </li>
     <li>
      Double click the block "Double Click to Plot Solutions" to
      <a href="matlab:open('hybrid.examples.bouncing_ball_with_input.postprocess')">
       <tt>
        generate plots
       </tt>
      </a>
     </li>
    </ol>
   </div>
   <h2 id="4">
    Simulink Model
   </h2>
   <p>
    The following diagram shows the Simulink model of the bouncing ball. When the Simulink model is open, the blocks can be viewed and modified by double clicking on them.
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_with_input_01.png" vspace="5"/>
   <p>
    Looking inside the hybrid system block 'HS' shows that the functions
    <img alt="$f, g, C,$" src="Help_bouncing_ball_with_input_eq01129529851149616991.png" style="width:42px;height:14px;"/>
    and
    <img alt="$D$" src="Help_bouncing_ball_with_input_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    are defined using MATLAB function blocks The contents of the blocks
    <b>
     flow map
    </b>
    <tt>
     f
    </tt>
    ,
    <b>
     flow set
    </b>
    <tt>
     C
    </tt>
    , etc., are shown below.
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_with_input_02.png" vspace="5"/>
   <p>
    The Simulink blocks for the hybrid system in this example are included below. The
    <i>
     Embedded MATLAB function blocks
    </i>
    <tt>
     f, C, g, D
    </tt>
    are edited by double-clicking on the blocks in Simulink.
   </p>
   <p>
    <b>
     flow map
    </b>
    <tt>
     f
    </tt>
    <b>
     block
    </b>
   </p>
   <pre class="language-matlab">
<span class="keyword">function</span> xdot = f(x, u, parameters)
    <span class="comment">% Flow map for Bouncing Ball with Input</span>
    v = x(2);
    xdot = [v; parameters.gamma];
<span class="keyword">end</span>

</pre>
   <p>
    <b>
     flow set
    </b>
    <tt>
     C
    </tt>
    <b>
     block
    </b>
   </p>
   <pre class="language-matlab">
<span class="keyword">function</span> inC  = C(x, u) 
    <span class="comment">% Flow set indicator for Bouncing Ball with Input</span>
    h = x(1);
    <span class="keyword">if</span> (h &gt;= u)  <span class="comment">% flow condition</span>
        inC = 1; <span class="comment">% report flow</span>
    <span class="keyword">else</span>
        inC = 0; <span class="comment">% do not report flow</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <p>
    <b>
     jump map
    </b>
    <tt>
     g
    </tt>
    <b>
     block
    </b>
   </p>
   <pre class="language-matlab">
 <span class="keyword">function</span> xplus = g(x, u, parameters)
    <span class="comment">% Jump map for Bouncing Ball with Input</span>
    lambda = parameters.lambda;
    v = x(2);
    xplus = [u; -lambda*v];
<span class="keyword">end</span>


</pre>
   <p>
    <b>
     jump set
    </b>
    <tt>
     D
    </tt>
    <b>
     block
    </b>
   </p>
   <pre class="language-matlab">
<span class="keyword">function</span> inD  = D(x, u) 
    <span class="comment">% Jump set indicator function for Bouncing Ball with Input.   </span>
    h = x(1);
    v = x(2);
    <span class="keyword">if</span> (h &lt;= u) &amp;&amp; (v &lt;= 0) <span class="comment">% jump condition</span>
        inD = 1; <span class="comment">% report jump</span>
    <span class="keyword">else</span>
        inD = 0; <span class="comment">% do not report jump</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <h2 id="7">
    Alternative Simulink Model
   </h2>
   <p>
    Above, the functions
    <img alt="$f, g, C,$" src="Help_bouncing_ball_with_input_eq01129529851149616991.png" style="width:42px;height:14px;"/>
    and
    <img alt="$D$" src="Help_bouncing_ball_with_input_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    are defined using MATLAB function blocks, but in some cases, one may want to use other Simulink blocks instead of writing custom functions. The Simulink model, below, shows the jump set
    <tt>
     D
    </tt>
    modeled in Simulink using operational blocks instead of a MATLAB function block.
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_with_input_03.png" vspace="5"/>
   <h2 id="8">
    Example Output
   </h2>
   <p>
    Let the input function be
    <img alt="$u(t,j) = 0.6$" src="Help_bouncing_ball_with_input_eq05297569468293708471.png" style="width:76px;height:15px;"/>
    for
    <img alt="$t \in [0, 2.5)$" src="Help_bouncing_ball_with_input_eq07571856407852459795.png" style="width:65px;height:15px;"/>
    and
    <img alt="$u(t, j) = 0$" src="Help_bouncing_ball_with_input_eq09867326761875749528.png" style="width:65px;height:15px;"/>
    for
    <img alt="$t \geq 2$" src="Help_bouncing_ball_with_input_eq12795703727632067907.png" style="width:32px;height:13px;"/>
    , and let
    <img alt="$\gamma = 9.81$" src="Help_bouncing_ball_with_input_eq00624305711098809046.png" style="width:54px;height:14px;"/>
    and
    <img alt="$\lambda=0.8$" src="Help_bouncing_ball_with_input_eq11105101249368346367.png" style="width:46px;height:11px;"/>
    . The solution to the bouncing ball system from
    <img alt="$x(0,0)=[1,0]^\top$" src="Help_bouncing_ball_with_input_eq00625332579508357416.png" style="width:97px;height:17px;"/>
    and with
    <tt>
     T=10
    </tt>
    ,
    <tt>
     J=20, |rule=1
    </tt>
    shows that the ball bounces at a height of
    <tt>
     0.6
    </tt>
    until
    <img alt="$t = 2$" src="Help_bouncing_ball_with_input_eq03599317120891285387.png" style="width:32px;height:10px;"/>
    , when the platform drops to
    <img alt="$0$" src="Help_bouncing_ball_with_input_eq11318174275339748612.png" style="width:6px;height:10px;"/>
    .
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_with_input_04.png" vspace="5"/>
   <p>
    The following plot depicts the hybrid arc for the height of the ball in hybrid time.
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_with_input_05.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Example Hybrid System with Embedded Functions (Bouncing Ball with Input)
% In this example, a ball bouncing on a moving platform is 
% modeled in Simulink as a hybrid system with an input, where the input
% determines the height of the platform.

%% 
% The files for this example are found in the <matlab:hybrid.internal.openHelp('MATLAB_packages') package>
% |hybrid.examples.bouncing_ball_with_input|:
% 
% * <matlab:open('hybrid.examples.bouncing_ball_with_input.initialize') initialize.m> 
% * <matlab:hybrid.examples.bouncing_ball_with_input.ball_with_input ball_with_input.slx>
% * <matlab:hybrid.examples.bouncing_ball_with_input.ball_with_input2 ball_with_input2.slx>
% * <matlab:open('hybrid.examples.bouncing_ball_with_input.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+bouncing_ball_with_input')) |Examples\+hybrid\+examples\bouncing_ball_with_input|>
% (clicking this link changes your working directory). 

%% Mathematical Model
% The bouncing ball system on a moving platform is modeled as a hybrid system
% with the following data: 
% 
% $$\left\{\begin{array}{ll}
% f(x,u):=\left[\begin{array}{c}
%    x_{2} \\
%  -\gamma
%  \end{array}\right],
%    & C := \{ (x,u) \in \mathbf{R}^{2} \times \mathbf{R} \mid x_{1} \geq u \}
%    \\ \\
% g(x,u):=\left[ \begin{array}{c} 
%                    u \\ -\lambda x_{2}
%                \end{array}\right],
%    & D: = \{ (x,u) \in \mathbf{R}^{2} \times \mathbf{R} \mid x_{1} \leq u, \
%   x_{2} \leq 0\}
% \end{array}\right.$$
% 
% where $\gamma >0$ is the acceleration due to gravity, $u$ is the height of the platform
% given as an input, and $\lambda \in [0,1)$ is the coefficient of restitution.

%% Steps to Run Model
% 
% The following procedure is used to simulate this example using the model in the file |Example_1_3.slx|:
% 
% # Open
% <matlab:hybrid.examples.bouncing_ball_with_input.ball_with_input |hybrid.examples.bouncing_ball_with_input.ball_with_input.slx|> 
% in Simulink.   
% # In Simulink, double click the block "Double Click to Initialize" to 
% <matlab:open('hybrid.examples.bouncing_ball_with_input.initialize') |initialize variables|> 
% (parameters, initial values, etc.). 
% # Start the simulation by clicking the "Run" button. Let the simulation
% finish.
% # Double click the block "Double Click to Plot Solutions" to
% <matlab:open('hybrid.examples.bouncing_ball_with_input.postprocess') |generate plots|> 

% Change working directory to the example folder.
hybrid.examples.bouncing_ball_with_input.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.bouncing_ball_with_input.ball_with_input');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, and x output by the simulation into a HybridArc object.
sol = HybridArc(t, j, x); %#ok<IJCL> (suppress a warning about 'j')

%% Simulink Model
% The following diagram shows the Simulink model of the bouncing ball.
% When the Simulink model is open, the blocks can be viewed and modified by
% double clicking on them.

% Open subsystem "HSu" in Example1_3.slx. A screenshot of the subsystem will be
% automatically included in the published document.
model_path = 'hybrid.examples.bouncing_ball_with_input.ball_with_input';
block_path = 'ball_with_input/HSu';
load_system(which(model_path))
open_system('ball_with_input/')
snapnow
close_system()

%%
% Looking inside the hybrid system block 'HS' shows that the functions $f, g,
% C,$ and $D$ are defined using MATLAB function blocks
% The contents of the blocks *flow map* |f|, *flow set* |C|, etc., 
% are shown below. 
load_system(which(model_path))
open_system(block_path, 'force') % The 'force' argument allows us to look under the mask.
snapnow
close_system()

%%
% The Simulink blocks for the hybrid system in this example are included below.
% The _Embedded MATLAB function blocks_ |f, C, g, D| are edited by
% double-clicking on the blocks in Simulink.
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_1_3/f.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_1_3/C.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_1_3/g.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_1_3/D.m</include>

%% Alternative Simulink Model
% Above, the functions $f, g, C,$ and $D$ are defined using MATLAB function
% blocks, but in some cases, one may want to use other Simulink blocks instead
% of writing custom functions.
% The Simulink model, below, shows the jump set |D| modeled in Simulink using
% operational blocks instead of a MATLAB function block.

% Open subsystem "HS" in Example1_4.slx. A screenshot of the subsystem will be
% automatically included in the published document.
warning('off','Simulink:Commands:LoadingOlderModel')
model_path = 'hybrid.examples.bouncing_ball_with_input.ball_with_input2';
load_system(which(model_path))
open_system('ball_with_input2/HS', 'force')
snapnow();

%% Example Output
% Let the input function be $u(t,j) = 0.6$ for $t \in [0, 2.5)$ and $u(t, j) = 0$
% for $t \geq 2$, and let $\gamma = 9.81$ and $\lambda=0.8$. 
% The solution to the bouncing ball system from $x(0,0)=[1,0]^\top$ and with
% |T=10|, |J=20, |rule=1| shows that the ball bounces at a height of |0.6| until $t
% = 2$, when the platform drops to $0$.

clf
plotFlows(sol)

%%
% The following plot depicts the hybrid arc for the height of the ball in hybrid time. 
clf
plotHybrid(sol.select(1))     
grid on
view(37.5, 30) 

%% 

% Clean up. It's important to include an empty line before this comment so it's
% not included in the HTML. 

% Close the Simulink file.
close_system 
warning('on','Simulink:Commands:LoadingOlderModel') % Renable warning.

% Navigate to the doc/ directory so that code is correctly included with
% "<include>src/...</include>" commands.
cd(hybrid.getFolderLocation('doc')) 

##### SOURCE END #####
-->
 </body>
</html>