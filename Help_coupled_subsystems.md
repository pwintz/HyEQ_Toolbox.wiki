<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Composing Multiple Hybrid Subsystems (Bouncing Ball on Moving Platform)
   </h1>
   <!--introduction-->
   <p>
    In this example, a ball bouncing on a moving platform is modeled in Simulink as a pair of interconnected hybrid systems with inputs.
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
    The files for this example are found in the
    [[package|MATLAB_packages]]
    <tt>
     hybrid.examples.coupled_subsystems
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.coupled_subsystems.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.coupled_subsystems.coupled">
       coupled.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.coupled_subsystems.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+coupled_subsystems'))">
     <tt>
      Examples\+hybrid\+examples\coupled_subsystems
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    Consider a bouncing ball
    <img alt="$\mathcal{H}_1$" src="Help_coupled_subsystems_eq10915717774803591671.png" style="width:17px;height:13px;"/>
    bouncing on a moving platform
    <img alt="$\mathcal{H}_2$" src="Help_coupled_subsystems_eq00739713502411442416.png" style="width:18px;height:13px;"/>
    . The ball accelerates due to gravity and both the ball and platform have discrete changes in velocity due to collisions between them. This problem lends itself to being modeled by a pair of interconnected hybrid systems because the states of each system affect the behavior of the other system. In this interconnection, the bouncing ball will contact the platform, bounce back up, and pushing the platform toward the ground. In order to model this system, the output of the bouncing ball becomes the input of the moving platform, and vice versa. The model includes disturbances to the velocities of the ball and platform.
   </p>
   <p>
    The bouncing ball is modeled as a hybrid subsystem
    <img alt="$\mathcal{H}_1$" src="Help_coupled_subsystems_eq10915717774803591671.png" style="width:17px;height:13px;"/>
    with
   </p>
   <div>
    <ul>
     <li>
      state
      <img alt="$\xi = [\xi_1 ,\xi_2]^\top$" src="Help_coupled_subsystems_eq15674827403710861702.png" style="width:74px;height:17px;"/>
      where
      <img alt="$\xi_1$" src="Help_coupled_subsystems_eq06194978143718946110.png" style="width:11px;height:14px;"/>
      is the height of the ball and
      <img alt="$\xi_2$" src="Help_coupled_subsystems_eq06103566263685583416.png" style="width:11px;height:14px;"/>
      is its velocity,
     </li>
     <li>
      output
      <img alt="$y_1 \in \mathbf{R}$" src="Help_coupled_subsystems_eq16922054176533260831.png" style="width:44px;height:14px;"/>
      , which is set to the height of the ball,
     </li>
     <li>
      inputs
      <img alt="$u_1 \in \mathbf{R}$" src="Help_coupled_subsystems_eq04913683612177783891.png" style="width:45px;height:13px;"/>
      , which is set to the height of the platform, and
     </li>
     <li>
      disturbances
      <img alt="$v_1 = [v_{11} , v_{12}]^\top \in \mathbf{R}^{2}$" src="Help_coupled_subsystems_eq08573780552839521427.png" style="width:127px;height:17px;"/>
      to the velocity of the ball during flows and jumps, respectively.
     </li>
    </ul>
   </div>
   <p>
    The model of
    <img alt="$\mathcal{H}_1$" src="Help_coupled_subsystems_eq10915717774803591671.png" style="width:17px;height:13px;"/>
    is then given as
   </p>
   <p>
    <img alt="$$
\left\{\begin{array}{ll}
f_1(\xi, u_1,v_1):=\left[\begin{array}{c}
   \xi_2 \\
   -\gamma + v_{11}
 \end{array}\right],
&amp; C_1 : = \{(\xi,u_1) \mid \xi_1 \geq u_1, u_1 \geq 0\}
\\ \\
g_1(\xi, u_1, v_1):=\left[\begin{array}{c}
   \xi_1 \\
   \lambda|\xi_2| + v_{12}
\end{array}\right],
     &amp;D_1: =\{(\xi,u_1) \mid \xi_1 =u_1, u_1 \geq 0\},
\\ \\
y_1 = h_1(\xi) := \xi_1
\end{array}\right.
$$" src="Help_coupled_subsystems_eq03861825465670706480.png" style="width:434px;height:124px;"/>
   </p>
   <p>
    where
    <img alt="$\gamma&gt;0$" src="Help_coupled_subsystems_eq10981905258369712007.png" style="width:35px;height:14px;"/>
    is the acceleration due to gravity, and
    <img alt="$\lambda \in [0,1)$" src="Help_coupled_subsystems_eq02611525270196218250.png" style="width:56px;height:15px;"/>
    is the cofficient of restitution for collisions between the ball and the platform.
   </p>
   <p>
    The platform is modeled as a hybrid subsystem
    <img alt="$\mathcal{H}_2$" src="Help_coupled_subsystems_eq00739713502411442416.png" style="width:18px;height:13px;"/>
    with
   </p>
   <div>
    <ul>
     <li>
      state
      <img alt="$\eta = [\eta_1 , \eta_2]^\top \in \mathbf{R}^{2}$" src="Help_coupled_subsystems_eq00879724918035443220.png" style="width:112px;height:17px;"/>
      where
      <img alt="$\eta_1$" src="Help_coupled_subsystems_eq07076351335681401907.png" style="width:11px;height:10px;"/>
      is the height of the platform and
      <img alt="$\eta_2$" src="Help_coupled_subsystems_eq12080316287864647635.png" style="width:12px;height:10px;"/>
      is its velocity,
     </li>
     <li>
      output
      <img alt="$y_2 \in \mathbf{R}$" src="Help_coupled_subsystems_eq18252613345201113818.png" style="width:44px;height:14px;"/>
      is set to the height of the platform,
     </li>
     <li>
      intput
      <img alt="$u_2 \in \mathbf{R}$" src="Help_coupled_subsystems_eq05918056300419643738.png" style="width:45px;height:13px;"/>
      is set to the height of the ball, and
     </li>
     <li>
      disturbances
      <img alt="$v_2 = [v_{21} , v_{22}]^\top \in \mathbf{R}^{2}$" src="Help_coupled_subsystems_eq11514682315689127451.png" style="width:127px;height:17px;"/>
      to velocity of the platform during flows and jumps, respecitvely.
     </li>
    </ul>
   </div>
   <p>
    The model of the platform system
    <img alt="$\mathcal{H}_2$" src="Help_coupled_subsystems_eq00739713502411442416.png" style="width:18px;height:13px;"/>
    is given by
   </p>
   <p>
    <img alt="$$\left\{\begin{array}{ll}
f_2(\eta,u_2,v_2):=\left[\begin{array}{c}
   \eta_2 \\
   -\eta_1-\beta\eta_2 +v_{12}
 \end{array} \right],
   &amp; C_2 : = \{(\eta,u_2) \mid \eta_1 \leq u_2, \eta_1 \geq 0\}
 \\ \\
g_2(\eta,u_2,v_2):=\left[\begin{array}{c}
   \eta_1 \\
   -\lambda|\eta_2| + v_{22}
\end{array} \right],
   &amp; D_2: =\{(\eta,u_2) \mid \eta_1 = u_2, \eta_1 \geq 0 \},
 \\ \\
y_2 = h_2(\eta) := \eta_1,
\end{array}\right.$$" src="Help_coupled_subsystems_eq10966466144066441288.png" style="width:472px;height:124px;"/>
   </p>
   <p>
    where
    <img alt="$\beta \geq 0$" src="Help_coupled_subsystems_eq13241335952293186252.png" style="width:36px;height:14px;"/>
    is a velocity damping coefficient.
   </p>
   <p>
    The interconnection between
    <img alt="$\mathcal H_1$" src="Help_coupled_subsystems_eq08850866369030943493.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal H_2$" src="Help_coupled_subsystems_eq17345953345412758164.png" style="width:18px;height:13px;"/>
    is defined by the input assignment
   </p>
   <p>
    <img alt="$$u_1 = y_2, \quad u_2 = y_1.$$" src="Help_coupled_subsystems_eq04663545683179336162.png" style="width:118px;height:10px;"/>
   </p>
   <p>
    The signals
    <img alt="$v_1$" src="Help_coupled_subsystems_eq06849534765725693228.png" style="width:11px;height:9px;"/>
    and
    <img alt="$v_2$" src="Help_coupled_subsystems_eq08029675337681719944.png" style="width:12px;height:9px;"/>
    are included as external inputs to the model to simulate the effects of environmental perturbations, such as a wind gust, on the system.
   </p>
   <h2 id="3">
    Simulink Model
   </h2>
   <p>
    The following diagram shows the Simulink model for the interconnected hybrid systems. The contents of the blocks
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
   <img alt="" hspace="5" src="Help_coupled_subsystems_01.png" vspace="5"/>
   <p>
    <b>
     The Simulink blocks for the bouncing ball
     <img alt="$\mathcal{H}_{1}$" src="Help_coupled_subsystems_eq00723100021200455380.png" style="width:17px;height:13px;"/>
     :
    </b>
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
<span class="keyword">function</span> xi_dot = f1(xi, u)
    <span class="comment">% Flow map for ball in Example 1.6</span>

    <span class="comment">% Magnitude of acceleration due to gravity.</span>
    gravity = 0.8;
    
    <span class="comment">% Input from disturbances.</span>
    v11 = u(2);
    v12 = u(3);

    <span class="comment">% Flow map</span>
    xi1_dot = xi(2);
    xi2_dot = -gravity + v11;

    xi_dot = [xi1_dot; xi2_dot];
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
<span class="keyword">function</span> inC  = C1(xi, u) 
    <span class="comment">% Flow set indicator for ball in Example 1.6</span>

    <span class="comment">% Input from platform's output.</span>
    y21 = u(1); <span class="comment">% Height of platform.</span>

    <span class="keyword">if</span> (xi(1) &gt;= y21 || xi(2) &gt;= 0)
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
<span class="keyword">function</span> xi_plus = g1(xi, u)
    <span class="comment">% Jump map for ball in Example 1.6</span>

    <span class="comment">% Constants</span>
    lambda = 0.8; <span class="comment">% Coefficient of restitution.</span>
    
    <span class="comment">% Input from disturbances.</span>
    v11 = u(2);
    v12 = u(3);

    xi_plus = [xi(1); lambda*abs(xi(2)) + v12];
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
<span class="keyword">function</span> inD = D1(xi, u) 
    <span class="comment">% Jump set indicator function for ball in Example 1.6</span>

    <span class="comment">% Input from platform's output.</span>
    y21 = u(1); <span class="comment">% Height of platform.</span>

    <span class="keyword">if</span> (xi(1) &lt;= y21 &amp;&amp; xi(2) &lt;= 0)
        inD = 1; <span class="comment">% report jump</span>
    <span class="keyword">else</span>
        inD = 0; <span class="comment">% do not report jump</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <p>
    <b>
     The Simulink blocks for the moving platform
     <img alt="$\mathcal{H}_{2}$" src="Help_coupled_subsystems_eq16489960259270824489.png" style="width:18px;height:13px;"/>
     :
    </b>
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
<span class="keyword">function</span> eta_dot = f2(eta, u)
<span class="comment">% Flow map for platform in Example 1.6.</span>

    <span class="comment">% Constants</span>
    beta = 2; <span class="comment">% Velocity damping coefficient.</span>

    <span class="comment">% Input from disturbances.</span>
    v21 = u(2);
    v22 = u(3);

    <span class="comment">% flow map</span>
    eta1_dot = eta(2);
    eta2_dot = -eta(1)-beta*eta(2)+v21;

    eta_dot = [eta1_dot; eta2_dot]; 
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
<span class="keyword">function</span> inC  = C2(eta, u) 
    <span class="comment">% Flow set indicator function for platform in Example 1.6.</span>

    <span class="comment">% Input from balls's output.</span>
    y1 = u(1); <span class="comment">% Height of ball.</span>
    
    <span class="keyword">if</span> (eta(1) &lt;= y1)
        inC = 1;  <span class="comment">% report flow</span>
    <span class="keyword">else</span>
        inC = 0;  <span class="comment">% do not report flow</span>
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
<span class="keyword">function</span> eta_plus = g2(eta, u)
<span class="comment">% Jump map for platform in Example 1.6.</span>

    <span class="comment">% Constants</span>
    lambda  = 0.8; <span class="comment">% Coefficient of bounce restitution.</span>
    
    <span class="comment">% Input from disturbances.</span>
    v21 = u(2);
    v22 = u(3);

    <span class="comment">% Jump map</span>
    eta_plus = [eta(1); -lambda*abs(eta(2))+v22];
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
<span class="keyword">function</span> inD  = D2(eta, u) 
    <span class="comment">% Jump set indicator function for platform in Example 1.6.</span>

    <span class="comment">% Input from balls's output.</span>
    y1 = u(1); <span class="comment">% Height of ball.</span>

    <span class="keyword">if</span> (eta(1) &gt;= y1)
        inD = 1; <span class="comment">% Report jump</span>
    <span class="keyword">else</span>
        inD = 0; <span class="comment">% Do not report jump</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <h2 id="6">
    Example Output
   </h2>
   <p>
    A solution to the composition of
    <img alt="$\mathcal{H}_1$" src="Help_coupled_subsystems_eq10915717774803591671.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal{H}_2$" src="Help_coupled_subsystems_eq00739713502411442416.png" style="width:18px;height:13px;"/>
    is shown below with
    <img alt="$\gamma = 0.8$" src="Help_coupled_subsystems_eq01466217690672704958.png" style="width:46px;height:14px;"/>
    ,
    <img alt="$\beta=2$" src="Help_coupled_subsystems_eq07772699026305868494.png" style="width:36px;height:14px;"/>
    ,
    <tt>
     T=18
    </tt>
    ,
    <tt>
     J=20
    </tt>
    , and
    <tt>
     rule=1
    </tt>
    . The inputs
    <img alt="$v_{11}$" src="Help_coupled_subsystems_eq04007437249637799581.png" style="width:17px;height:9px;"/>
    ,
    <img alt="$v_{12}$" src="Help_coupled_subsystems_eq16620356291832284444.png" style="width:17px;height:9px;"/>
    ,
    <img alt="$v_{22}$" src="Help_coupled_subsystems_eq00988361737870523890.png" style="width:17px;height:9px;"/>
    are zero and
    <img alt="$v_{21}$" src="Help_coupled_subsystems_eq13586911169403022662.png" style="width:17px;height:9px;"/>
    is a sinusoidal signal.
   </p>
   <img alt="" hspace="5" src="Help_coupled_subsystems_02.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Composing Multiple Hybrid Subsystems (Bouncing Ball on Moving Platform)
% In this example, a ball bouncing on a moving platform is modeled in Simulink
% as a pair of interconnected hybrid systems with inputs.  
 
%% 
% The files for this example are found in the <matlab:hybrid.internal.openHelp('MATLAB_packages') package>
% |hybrid.examples.coupled_subsystems|:
% 
% * <matlab:open('hybrid.examples.coupled_subsystems.initialize') initialize.m> 
% * <matlab:hybrid.examples.coupled_subsystems.coupled coupled.slx> 
% * <matlab:open('hybrid.examples.coupled_subsystems.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+coupled_subsystems')) |Examples\+hybrid\+examples\coupled_subsystems|>
% (clicking this link changes your working directory). 

%% Mathematical Model
% Consider a bouncing ball $\mathcal{H}_1$ bouncing on a moving platform
% $\mathcal{H}_2$. The ball accelerates due to gravity and both the ball and
% platform have discrete changes in velocity due to collisions between them. 
% This problem lends itself to being modeled by a pair of interconnected hybrid
% systems because the states of each system affect the 
% behavior of the other system. In this interconnection, the bouncing ball will
% contact the platform, bounce back up, and pushing the
% platform toward the ground. In order to model this system,
% the output of the bouncing ball becomes the input of the moving platform, and
% vice versa. The model includes disturbances to the velocities
% of the ball and platform.
% 
% The bouncing ball is modeled as a hybrid subsystem $\mathcal{H}_1$ with 
% 
% * state $\xi = [\xi_1 ,\xi_2]^\top$ where $\xi_1$ is the height of the ball and 
% $\xi_2$ is its velocity, 
% * output $y_1 \in \mathbf{R}$, which is set to the height of the ball, 
% * inputs $u_1 \in \mathbf{R}$, which is set to the height of the platform, and
% * disturbances $v_1 = [v_{11} , v_{12}]^\top \in \mathbf{R}^{2}$ to the
% velocity of the ball during flows and jumps, respectively. 
% 
% The model of $\mathcal{H}_1$ is then given as
% 
% $$
% \left\{\begin{array}{ll}
% f_1(\xi, u_1,v_1):=\left[\begin{array}{c}
%    \xi_2 \\
%    -\gamma + v_{11}
%  \end{array}\right],
% & C_1 : = \{(\xi,u_1) \mid \xi_1 \geq u_1, u_1 \geq 0\}
% \\ \\
% g_1(\xi, u_1, v_1):=\left[\begin{array}{c}
%    \xi_1 \\
%    \lambda|\xi_2| + v_{12}
% \end{array}\right],
%      &D_1: =\{(\xi,u_1) \mid \xi_1 =u_1, u_1 \geq 0\}, 
% \\ \\
% y_1 = h_1(\xi) := \xi_1
% \end{array}\right.
% $$
% 
% where $\gamma>0$ is the acceleration due to gravity, and $\lambda \in [0,1)$
% is the cofficient of restitution for 
% collisions between the ball and the platform. 
% 
% The platform is modeled as a hybrid subsystem $\mathcal{H}_2$ with 
% 
% * state $\eta = [\eta_1 , \eta_2]^\top \in \mathbf{R}^{2}$
%  where $\eta_1$ is the height of the platform and $\eta_2$ is its velocity,
% * output $y_2 \in \mathbf{R}$ is set to the height of the platform, 
% * intput $u_2 \in \mathbf{R}$ is set to the height of the ball, and 
% * disturbances $v_2 = [v_{21} , v_{22}]^\top \in \mathbf{R}^{2}$ to velocity of
% the platform during flows and jumps, respecitvely.
% 
% The model of the platform system $\mathcal{H}_2$ is given by
% 
% $$\left\{\begin{array}{ll}
% f_2(\eta,u_2,v_2):=\left[\begin{array}{c}
%    \eta_2 \\
%    -\eta_1-\beta\eta_2 +v_{12}
%  \end{array} \right],
%    & C_2 : = \{(\eta,u_2) \mid \eta_1 \leq u_2, \eta_1 \geq 0\}
%  \\ \\
% g_2(\eta,u_2,v_2):=\left[\begin{array}{c}
%    \eta_1 \\
%    -\lambda|\eta_2| + v_{22}
% \end{array} \right],
%    & D_2: =\{(\eta,u_2) \mid \eta_1 = u_2, \eta_1 \geq 0 \},
%  \\ \\
% y_2 = h_2(\eta) := \eta_1, 
% \end{array}\right.$$
% 
% where $\beta \geq 0$ is a velocity damping coefficient.
% 
% The interconnection between $\mathcal H_1$ and $\mathcal H_2$ is
% defined by the input assignment 
% 
% $$u_1 = y_2, \quad u_2 = y_1.$$
%
% The signals $v_1$  and $v_2$ are included as external inputs to the model 
% to simulate the effects of environmental perturbations, such as a wind
% gust, on the system.

% Run the initialization script.
hybrid.examples.coupled_subsystems.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.coupled_subsystems.coupled');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, and x output by the simulation into a HybridArc object.
sol_1 = HybridArc(t1, j1, x1);
sol_2 = HybridArc(t2, j2, x2);

xi1_arc = sol_1.select(1);                   
xi2_arc = sol_1.select(2);               
eta1_arc = sol_2.select(1);            
eta2_arc = sol_2.select(2);

%% Simulink Model
% The following diagram shows the Simulink model for the interconnected hybrid
% systems. The contents of the blocks *flow map* |f|, *flow set* |C|, etc., are
% shown below.

% Open .slx model. A screenshot of the subsystem will be
% automatically included in the published document.
model_path = 'hybrid.examples.coupled_subsystems.coupled';
open_system(which(model_path))

%% 
% *The Simulink blocks for the bouncing ball $\mathcal{H}_{1}$:*
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_1_6/f1.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_1_6/C1.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_1_6/g1.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_1_6/D1.m</include>
%%
% *The Simulink blocks for the moving platform $\mathcal{H}_{2}$:*
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_1_6/f2.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_1_6/C2.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_1_6/g2.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_1_6/D2.m</include>

%% Example Output
% 
% A solution to the composition of $\mathcal{H}_1$ and
% $\mathcal{H}_2$ is shown below with $\gamma = 0.8$, $\beta=2$, |T=18|, |J=20|,
% and |rule=1|. The inputs $v_{11}$, $v_{12}$, $v_{22}$ are zero and $v_{21}$ is a
% sinusoidal signal.
figure(1) % H1 Flows and Jumps        
clf       

hpb = HybridPlotBuilder();

sp1 = subplot(2,1,1);
hpb.flowColor('blue')...
    .jumpColor([0 0 0.5]) % dark blue.
hpb.legend('$\xi_1$ (Ball)').plotFlows(xi1_arc) 
hold on
hpb.flowColor('red')...
    .jumpColor([0.7 0 0]) % dark red. 
hpb.legend('$\eta_1$ (Platform)').title('Height').plotFlows(eta1_arc) 
grid on         
ylim([min(0, min(xi1_arc.x)), inf])                    
                                      
sp2 = subplot(2,1,2);
hpb.flowColor('blue')...
    .jumpColor([0 0 0.5]) % dark blue.
hpb.legend('$\xi_2$ (Ball)').plotFlows(xi2_arc) 
hold on
hpb.flowColor('red')...
    .jumpColor([0.7 0 0]) % dark red. 
hpb.legend({'$\eta_2$ (Platform)'}, 'Location', 'best').title('Velocity').plotFlows(eta2_arc) 
grid on   
ylim('padded')                   

%% 

% Clean up. It's important to include an empty line before this comment so it's
% not included in the HTML. 

% Close the Simulink file.
close_system 
warning('on','Simulink:Commands:LoadingOlderModel') % Renable warning.

% Navigate to the doc/ directory so that code is correctly included with
% "<include>src/...</include>" commands.
cd(hybrid.getFolderLocation('doc')) 

% This example was writen by Ricardo Sanfelice and revised by Paul Wintz.

##### SOURCE END #####
-->
 </body>
</html>