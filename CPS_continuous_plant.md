<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    CPS Component: Continuous-time Plant (Mobile Robot)
   </h1>
   <!--introduction-->
   <p>
    In this example a unicycle type mobile robot is simulated using the hybrid system toolbox. It is assumed that the forward velocity can be either 1 or 0, and the control command is
    $u\in\mathbf{R}$
    . The control input is assumed be remain between
    $\pm 1$
    , i.e.,
    $u \in [U_{\min},\ U_{\max}] := [-1,+1]$
    . Moreover, the unicycle is initialized at the origin and required to reach the boundry of a circle of radius
    $X_{\max}$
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
       Simulink Model
      </a>
     </li>
     <li>
      <a href="#6">
       Example Output
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the package
    <tt>
     hybrid.examples.mobile_robot
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.mobile_robot.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.mobile_robot.mobile_robot">
       mobile_robot.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.mobile_robot.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+mobile_robot'))">
     <tt>
      Examples\+hybrid\+examples\mobile_robot
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    A unicycle mobile robot is a continuous-time nonlinear system. Let
    $x_1$
    and
    $x_2$
    be the position of the unicycle on 2D plane and
    $x_3$
    be the orientation. The kinematics model is given by
   </p>
   <p>
    $$\begin{array}{ll}
\dot x_1 = v \sin x_3\\
\dot x_2 = v \cos x_3\\
\dot x_3 = u,
\end{array}$$
   </p>
   <p>
    where the forward velocity
    $v$
    is assumed to be constant, and without loss of generality
    $v = 1$
    . The states and input of the system are
    $(x_1,x_2,x_3)\in\mathbf{R}^{3}$
    and
    $u \in \mathbf{R}$
    , respectively. We express this system as a hybrid control system with the following data:
   </p>
   <p>
    $$\begin{array}{ll}
f(x,u):=\left[\begin{array}{c}
   \sin x_{3} \\
   \cos x_{3} \\
   u
 \end{array}\right],
   &amp; C := \{ (x,u) \in \mathbf{R}^{3} \times \mathbf{R}
              \mid u \in [U_{\min},\ U_{\max}], x_1^2 + x_2^2 \leq X^2_{\max}\} \\ \\
g(x,u):=\left[ \begin{array}{c}
                   0 \\
                   0 \\
                   0
               \end{array}\right],
   &amp; D: = \emptyset
\end{array}$$
   </p>
   <h2 id="3">
    Simulink Model
   </h2>
   <p>
    The following diagram shows the Simulink model for this example. The mobile robot is represented by the
    <tt>
     Continuous-time Plant
    </tt>
    block.
   </p>
   <img alt="" hspace="5" src="CPS_continuous_plant_01.png" vspace="5"/>
   <p>
    A Continuous-time Plant block contains user-defined a
    <b>
     flow map
    </b>
    $f$
    block and
    <b>
     flow set
    </b>
    $C$
    block.
   </p>
   <img alt="" hspace="5" src="CPS_continuous_plant_02.png" vspace="5"/>
   <p>
    The flow map and flow set functions in this example are included below.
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
<span class="keyword">function</span> xdot = f(x, u)
    <span class="comment">% Flow map for plant.</span>
    xdot = [sin(x(3)); cos(x(3)); u];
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
<span class="keyword">function</span> inC  = C(x, u, parameters) 
    <span class="comment">% Flow set indicator function for plant.</span>
    x1 = x(1);
    x2 = x(2);
    minU = parameters.minU;
    maxU = parameters.maxU;
    maxX = parameters.maxX;
    <span class="keyword">if</span> u &gt;= minU &amp;&amp; u &lt;= maxU &amp;&amp; x1^2+x2^2 &lt;= maxX^2
        inC = 1; <span class="comment">% report flow</span>
    <span class="keyword">else</span>
        inC = 0; <span class="comment">% do not report flow</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <p>
    The
    <b>
     jump set
    </b>
    <tt>
     C
    </tt>
    <b>
     block
    </b>
    is given as a constant block with value zero and the
    <b>
     jump map
    </b>
    <tt>
     D
    </tt>
    <b>
     block
    </b>
    is unused.
   </p>
   <h2 id="6">
    Example Output
   </h2>
   <p>
    The following plot shows a solution to the closed-loop system. The robot starts at the origin and then drives until it eventually hits the target set, which is a circle with radius 5 centered at the origin.
   </p>
   <img alt="" hspace="5" src="CPS_continuous_plant_03.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% CPS Component: Continuous-time Plant (Mobile Robot)
% In this example a unicycle type mobile robot is simulated using the hybrid
% system toolbox. It is assumed that the forward 
% velocity can be either 1 or 0, and the control command is $u\in\mathbf{R}$.
% The control input is assumed be remain between $\pm 1$, i.e., $u \in
% [U_{\min},\ U_{\max}] := [-1,+1]$. Moreover, the unicycle is initialized at
% the origin and required to reach the boundry of a circle of radius $X_{\max}$
%% 
% The files for this example are found in the package
% |hybrid.examples.mobile_robot|:
% 
% * <matlab:open('hybrid.examples.mobile_robot.initialize') initialize.m> 
% * <matlab:hybrid.examples.mobile_robot.mobile_robot mobile_robot.slx> 
% * <matlab:open('hybrid.examples.mobile_robot.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+mobile_robot')) |Examples\+hybrid\+examples\mobile_robot|>
% (clicking this link changes your working directory). 
%% Mathematical Model
% A unicycle mobile robot is a continuous-time nonlinear system. Let $x_1$ and
% $x_2$ be the position of the unicycle on 2D plane and $x_3$ be the
% orientation. The kinematics model is given by
%
% $$\begin{array}{ll}
% \dot x_1 = v \sin x_3\\
% \dot x_2 = v \cos x_3\\
% \dot x_3 = u,
% \end{array}$$
%
% where the forward velocity $v$ is assumed to be constant, and without
% loss of generality $v = 1$. The states and input of the system are
% $(x_1,x_2,x_3)\in\mathbf{R}^{3}$ and $u \in \mathbf{R}$, respectively.
% We express this system as a hybrid control system with the following
% data:
% 
% $$\begin{array}{ll}
% f(x,u):=\left[\begin{array}{c}
%    \sin x_{3} \\
%    \cos x_{3} \\
%    u
%  \end{array}\right],
%    & C := \{ (x,u) \in \mathbf{R}^{3} \times \mathbf{R} 
%               \mid u \in [U_{\min},\ U_{\max}], x_1^2 + x_2^2 \leq X^2_{\max}\} \\ \\
% g(x,u):=\left[ \begin{array}{c} 
%                    0 \\
%                    0 \\   
%                    0
%                \end{array}\right],
%    & D: = \emptyset
% \end{array}$$

% Run the initialization script.
hybrid.examples.mobile_robot.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.mobile_robot.mobile_robot');
sim(simulink_model_path)
close_system
close all

%% Simulink Model
% The following diagram shows the Simulink model for this example. 
% The mobile robot is represented by the |Continuous-time Plant| block.

% Open .slx model. A screenshot of the subsystem will be
% automatically included in the published document.
model_path = 'hybrid.examples.mobile_robot.mobile_robot';
block_path = 'mobile_robot/Continuous-time Plant';
open_system(which(model_path))
snapnow
close_system

%% 
% A Continuous-time Plant block contains user-defined a *flow map* $f$ block and 
% *flow set* $C$ block.
load_system(which(model_path))
open_system(block_path, 'force') % Look under mask.
snapnow
close_system 

%%
% The flow map and flow set functions in this example are included below.
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_CPS_ContinuousPlant_2/f.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_CPS_ContinuousPlant_2/C.m</include>
%
% The *jump set* |C| *block* is given as a constant block with value zero
% and the *jump map* |D| *block* is unused.

%% Example Output
% The following plot shows a solution to the closed-loop system. The robot
% starts at the origin and then drives until it eventually hits the target set,
% which is a circle with radius 5 centered at the origin. 
hybrid.examples.mobile_robot.postprocess

%% 

% Clean up. It's important to include an empty line before this comment so it's
% not included in the HTML. 

% Renable warning
warning('on','Simulink:Commands:LoadingOlderModel')

% Change to the doc directory so that the example code is correctly included.
cd(hybrid.getFolderLocation('doc'))

##### SOURCE END #####
-->
 </body>
</html>