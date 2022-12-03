<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Example Hybrid System with External Functions (Bouncing Ball)
   </h1>
   <!--introduction-->
   <p>
    In this example, a bouncing ball is modeled in Simulink as a hybrid system.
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
      <a href="#7">
       How to Run
      </a>
     </li>
     <li>
      <a href="#8">
       Solution
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the
    [[package|MATLAB_packages]]
    <tt>
     hybrid.examples.bouncing_ball
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.bouncing_ball.initialize')">
       <tt>
        initialize.m
       </tt>
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.bouncing_ball.bouncing_ball">
       <tt>
        bouncing_ball.slx
       </tt>
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.bouncing_ball.C')">
       <tt>
        C.m
       </tt>
      </a>
      ,
      <a href="matlab:open('hybrid.examples.bouncing_ball.f')">
       <tt>
        f.m
       </tt>
      </a>
      ,
      <a href="matlab:open('hybrid.examples.bouncing_ball.D')">
       <tt>
        D.m
       </tt>
      </a>
      ,
      <a href="matlab:open('hybrid.examples.bouncing_ball.g')">
       <tt>
        g.m
       </tt>
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.bouncing_ball.postprocess')">
       <tt>
        postprocess.m
       </tt>
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+bouncing_ball'))">
     <tt>
      Examples\+hybrid\+examples\bouncing_ball
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <p>
    For the same system modeled using the MATLAB-based HyEQ solver, see
    [[here|HybridSystem_demo]]
    .
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    The bouncing ball is modeled as a hybrid system with the following data:
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
f(x) := \left[\begin{array}{c}
      x_{2} \\
    -\gamma
 \end{array}\right],
   &amp; C := \{ x \in \mathbf{R}^{2} \times \mathbf{R} \mid x_{1} \geq 0 \}
\\ \\
g(x) := \left[ \begin{array}{c}
             0 \\ -\lambda x_{2}
        \end{array}\right],
   &amp; D := \{x \in \mathbf{R}^2 \times \mathbf{R} \mid x_1 \leq 0,\ x_2 \leq 0\}
\end{array}$$" src="Help_bouncing_ball_eq13912293053735766551.png" style="width:368px;height:89px;"/>
   </p>
   <p>
    where
    <img alt="$\gamma &gt; 0$" src="Help_bouncing_ball_eq07815018058333372610.png" style="width:35px;height:14px;"/>
    is the acceleration due to gravity and
    <img alt="$\lambda \in [0,1)$" src="Help_bouncing_ball_eq02611525270196218250.png" style="width:56px;height:15px;"/>
    is the coefficient of restitution. For this example, we consider a ball bouncing on a floor at zero height.
   </p>
   <h2 id="3">
    Simulink Model
   </h2>
   <p>
    The following diagram shows the Simulink model of the bouncing ball. When the Simulink model is open, the blocks can be viewed and modified by double clicking on them.
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_01.png" vspace="5"/>
   <p>
    Double-click black hybrid system
    <img alt="$\mathcal{H}$" src="Help_bouncing_ball_eq11797507246274464710.png" style="width:12px;height:11px;"/>
    block open a dialog box where you can specify function handles for
    <img alt="$f$" src="Help_bouncing_ball_eq02527148203711597490.png" style="width:8px;height:14px;"/>
    ,
    <img alt="$g$" src="Help_bouncing_ball_eq08202502916237421757.png" style="width:7px;height:10px;"/>
    ,
    <img alt="$C$" src="Help_bouncing_ball_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    , and
    <img alt="$D$" src="Help_bouncing_ball_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    , and other system configuration options.
   </p>
   <p>
    <img src="images/bb_mask_dialog.png" style="width: 100%; max-width: 450px; object-fit: contain"/>
   </p>
   <p>
    To "look inside" the block, click the arrow in the lower-left corner of the block or open the block's context menu and select Mask &gt; Look Under Mask. (To implement a hybrid system with external functions, you do not need to modify anything under the mask. All the necessary configuration is done in the mask dialog box.) The contents of the hybrid system block are shown here.
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_02.png" vspace="5"/>
   <p>
    The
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
    ,
    <b>
     jump map
    </b>
    <tt>
     g
    </tt>
    , and
    <b>
     jump set
    </b>
    <tt>
     D
    </tt>
    are defined by interpreted MATLAB function blocks. These blocks call the MATLAB functions chosen in the mask dialog, namely
    <a href="matlab:open('hybrid.examples.bouncing_ball.C')">
     <tt>
      C.m
     </tt>
    </a>
    ,
    <a href="matlab:open('hybrid.examples.bouncing_ball.f')">
     <tt>
      f.m
     </tt>
    </a>
    ,
    <a href="matlab:open('hybrid.examples.bouncing_ball.D')">
     <tt>
      D.m
     </tt>
    </a>
    ,
    <a href="matlab:open('hybrid.examples.bouncing_ball.g')">
     <tt>
      g.m
     </tt>
    </a>
    in the
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+bouncing_ball'))">
     <tt>
      hybrid.examples.bouncing_ball
     </tt>
    </a>
    package. The MATLAB source code each function is included below.
   </p>
   <p>
    <b>
     f.m:
    </b>
   </p>
   <pre class="language-matlab">
<span class="keyword">function</span> xdot = f(x, parameters)
    <span class="comment">% Flow map for Bouncing Ball.</span>
    gamma = parameters.gamma; <span class="comment">% Acceleration due to gravity.</span>
    xdot = [x(2); gamma];
<span class="keyword">end</span>

</pre>
   <p>
    <b>
     C.m:
    </b>
   </p>
   <pre class="language-matlab">
<span class="keyword">function</span> inside_C = C(x, ~) 
    <span class="comment">% Flow set for Bouncing Ball.</span>
    <span class="comment">% Return 0 if outside of C, and 1 if inside C</span>
    <span class="keyword">if</span> x(1) &gt;= 0 <span class="comment">% Flow if height is nonnegative.</span>
        inside_C = 1;
    <span class="keyword">else</span> 
        inside_C = 0;
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <p>
    <b>
     g.m:
    </b>
   </p>
   <pre class="language-matlab">
<span class="keyword">function</span> xplus = g(x, parameters)
    <span class="comment">% Jump map for Bouncing Ball.</span>
    lambda = parameters.lambda; <span class="comment">% Coefficient of bounce restitution.</span>
    xplus = [-x(1); -lambda*x(2)];
<span class="keyword">end</span>

</pre>
   <p>
    <b>
     D.m:
    </b>
   </p>
   <pre class="language-matlab">
<span class="keyword">function</span> inside_D = D(x, ~) 
    <span class="comment">% Jump set for Bouncing Ball.</span>
    <span class="comment">% Return 0 if outside of D, and 1 if inside D</span>
    <span class="keyword">if</span> (x(1) &lt;= 0 &amp;&amp; x(2) &lt;= 0)
        inside_D = 1;
    <span class="keyword">else</span> 
        inside_D = 0;
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <h2 id="7">
    How to Run
   </h2>
   <p>
    The following procedure is used to simulate this example:
   </p>
   <div>
    <ol>
     <li>
      Open
      <a href="matlab:hybrid.examples.bouncing_ball.bouncing_ball">
       hybrid.examples.bouncing_ball.bouncing_ball
      </a>
      . It may take a few seconds for Simulink to open.
     </li>
     <li>
      In Simulink, double click the block "Double Click to Initialize" to
      <a href="matlab:open('hybrid.examples.bouncing_ball.initialize')">
       initialize values
      </a>
      (initial conditions, parameters, etc.).
     </li>
     <li>
      Start the simulation by clicking the "Run" button. Let the simulation finish.
     </li>
     <li>
      Double click the block "Double Click to Plot Solutions" to
      <a href="matlab:open('hybrid.examples.bouncing_ball.postprocess')">
       generate plots
      </a>
      .
     </li>
    </ol>
   </div>
   <h2 id="8">
    Solution
   </h2>
   <p>
    A solution to the bouncing ball system from
    <img alt="$x(0,0)=[1,0]^\top$" src="Help_bouncing_ball_eq00625332579508357416.png" style="width:97px;height:17px;"/>
    and with
    <tt>
     TSPAN = [0 10]
    </tt>
    ,
    <tt>
     JSPAN = [0 20]
    </tt>
    ,
    <tt>
     rule = 1
    </tt>
    ,
    <img alt="$g = -9.8$" src="Help_bouncing_ball_eq13646144333099981226.png" style="width:57px;height:14px;"/>
    , and
    <img alt="$\lambda = 0.9$" src="Help_bouncing_ball_eq07148858646722997024.png" style="width:46px;height:11px;"/>
    is shown plotted against continuous time
    <img alt="$t$" src="Help_bouncing_ball_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    :
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_03.png" vspace="5"/>
   <p>
    and against discrete time
    <img alt="$j$" src="Help_bouncing_ball_eq06791872479074567463.png" style="width:6px;height:14px;"/>
    :
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_04.png" vspace="5"/>
   <p>
    The next plot depicts the corresponding hybrid arc for the position state.
   </p>
   <img alt="" hspace="5" src="Help_bouncing_ball_05.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Example Hybrid System with External Functions (Bouncing Ball)
% In this example, a bouncing ball is modeled in Simulink as a hybrid system.
%% 
% The files for this example are found in the <matlab:hybrid.internal.openHelp('MATLAB_packages') package>
% |hybrid.examples.bouncing_ball|:
% 
% * <matlab:open('hybrid.examples.bouncing_ball.initialize') |initialize.m|> 
% * <matlab:hybrid.examples.bouncing_ball.bouncing_ball |bouncing_ball.slx|> 
% * <matlab:open('hybrid.examples.bouncing_ball.C') |C.m|>,  
%   <matlab:open('hybrid.examples.bouncing_ball.f') |f.m|>, 
%   <matlab:open('hybrid.examples.bouncing_ball.D') |D.m|>,
%   <matlab:open('hybrid.examples.bouncing_ball.g') |g.m|> 
% * <matlab:open('hybrid.examples.bouncing_ball.postprocess') |postprocess.m|> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+bouncing_ball')) |Examples\+hybrid\+examples\bouncing_ball|>
% (clicking this link changes your working directory). 
% 
% For the same system modeled using the MATLAB-based HyEQ
% solver, see <matlab:hybrid.internal.openHelp('HybridSystem_demo') here>.

%% Mathematical Model
% 
% The bouncing ball is modeled as a hybrid system with the following data: 
% 
% $$\begin{array}{ll}
% f(x) := \left[\begin{array}{c}
%       x_{2} \\
%     -\gamma
%  \end{array}\right],
%    & C := \{ x \in \mathbf{R}^{2} \times \mathbf{R} \mid x_{1} \geq 0 \} 
% \\ \\
% g(x) := \left[ \begin{array}{c} 
%              0 \\ -\lambda x_{2}
%         \end{array}\right],
%    & D := \{x \in \mathbf{R}^2 \times \mathbf{R} \mid x_1 \leq 0,\ x_2 \leq 0\}
% \end{array}$$
% 
% where $\gamma > 0$ is the acceleration due to gravity
% and $\lambda \in [0,1)$ is the coefficient of restitution.
% For this example, we consider a ball bouncing on a floor at zero height.

%% Simulink Model
% The following diagram shows the Simulink model of the bouncing ball. 
% When the Simulink model is open, the blocks can be viewed and modified by
% double clicking on them.

% Open subsystem "HS" in Example1_3.slx. A screenshot of the subsystem will be
% automatically included in the published document.
warning('off','Simulink:Commands:LoadingOlderModel')
example_name = 'bouncing_ball';
model_path = ['hybrid.examples.', example_name ,'.', example_name];
load_system(which(model_path))
open_system(example_name)
snapnow
close_system()

%%
% Double-click black hybrid system $\mathcal{H}$ block open a dialog box where
% you can specify function handles for $f$, $g$, $C$, and $D$, and other system
% configuration options. 
% 
% <html> 
% <img src="images/bb_mask_dialog.png"  style='width: 100%; max-width: 450px; object-fit: contain'> 
% </html>

%% 
% To "look inside" the block, click the arrow in the
% lower-left corner of the block or open the block's context menu and select
% Mask > Look Under Mask. (To implement a hybrid system with external functions,
% you do not need to modify anything under the mask. All the necessary
% configuration is done in the mask dialog box.)
% The contents of the hybrid system block are shown here. 
block_path = [example_name, '/Hybrid System'];
load_system(which(model_path))
open_system(block_path, 'force')
snapnow
close_system()

%%
% The *flow map* |f|, *flow set* |C|, *jump map* |g|, and 
% *jump set* |D| are defined by interpreted MATLAB function blocks. 
% These blocks call the MATLAB functions chosen in the mask dialog, namely 
% <matlab:open('hybrid.examples.bouncing_ball.C') |C.m|>,  
% <matlab:open('hybrid.examples.bouncing_ball.f') |f.m|>, 
% <matlab:open('hybrid.examples.bouncing_ball.D') |D.m|>,
% <matlab:open('hybrid.examples.bouncing_ball.g') |g.m|> 
% in the 
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+bouncing_ball')) |hybrid.examples.bouncing_ball|>
% package.
% The MATLAB source code each function is included below.
%
% *f.m:*
% 
% <include>src/Matlab2tex_1_2/f.m</include>
%
% *C.m:*
% 
% <include>src/Matlab2tex_1_2/C.m</include>
%
% *g.m:*
% 
% <include>src/Matlab2tex_1_2/g.m</include>
%
% *D.m:*
% 
% <include>src/Matlab2tex_1_2/D.m</include>

%% How to Run
% The following procedure is used to simulate this example:
% 
% # Open <matlab:hybrid.examples.bouncing_ball.bouncing_ball
% hybrid.examples.bouncing_ball.bouncing_ball>. It may take a few seconds for Simulink to open.
% # In Simulink, double click the block "Double Click to Initialize" to
% <matlab:open('hybrid.examples.bouncing_ball.initialize') initialize values> (initial conditions, parameters, etc.).
% # Start the simulation by clicking the "Run" button. Let the simulation
% finish.
% # Double click the block "Double Click to Plot Solutions" to
% <matlab:open('hybrid.examples.bouncing_ball.postprocess') generate plots>.

hybrid.examples.bouncing_ball.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.bouncing_ball.bouncing_ball');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, and x output by the simulation into a HybridArc object.
sol = HybridArc(t, j, x); %#ok<IJCL> (suppress a warning about 'j')

%% Solution
% A solution to the bouncing ball system from 
% $x(0,0)=[1,0]^\top$ and with 
% |TSPAN = [0 10]|, |JSPAN = [0 20]|, |rule = 1|, $g = -9.8$, and $\lambda =
% 0.9$
% is shown plotted against continuous time $t$:
figure(1)
clf
hpb = HybridPlotBuilder().subplots('on').titles('Height', 'Velocity');
hpb.plotFlows(sol)
%%
% and against discrete time $j$:
figure(1)
clf
hpb.plotJumps(sol)

%%
% The next plot depicts the corresponding hybrid arc for the position state.
clf
hpb.plotHybrid(sol.select(1))     
grid on
view(37.5,30)

%%

% Navigate to the doc/ directory so that code is correctly included with
% "<include>src/...</include>" commands.
cd(hybrid.getFolderLocation('doc')) 

warning('on','Simulink:Commands:LoadingOlderModel') % Renable warning.

##### SOURCE END #####
-->
 </body>
</html>