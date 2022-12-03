<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Example 1: Vehicle on Path with Boundaries
   </h1>
   <!--introduction-->
   <p>
    In this example, a vehicle is controlled such that it moves along a path.
   </p>
   <!--/introduction-->
   <h2>
    Contents
   </h2>
   <div>
    <ul>
     <li>
      <a href="#3">
       Mathematical Model
      </a>
     </li>
     <li>
      <a href="#4">
       Simulink Model
      </a>
     </li>
     <li>
      <a href="#5">
       Example Output
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the
    [[package|MATLAB_packages]]
    <tt>
     hybrid.examples.vehicle_on_constrained_path
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.vehicle_on_constrained_path.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.vehicle_on_constrained_path.vehicle_on_path">
       vehicle_on_path.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.vehicle_on_constrained_path.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+vehicle_on_constrained_path'))">
     <tt>
      Examples\+hybrid\+examples\vehicle_on_constrained_path
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <p>
    Consider a vehicle modeled by a Dubins vehicle model with state vector
    <img alt="$x=[\xi_1, \xi_2, \xi_3]^\top$" src="Example_vehicle_on_path_eq06207302130113598930.png" style="width:94px;height:17px;"/>
    and with dynamics given by
    <img alt="$\dot{\xi_1}=u\cos{\xi_3}$" src="Example_vehicle_on_path_eq07544140748492719450.png" style="width:76px;height:17px;"/>
    ,
    <img alt="$\dot{\xi_2}=u\sin{\xi_3}$" src="Example_vehicle_on_path_eq10599401375844567209.png" style="width:74px;height:17px;"/>
    , and
    <img alt="$\dot{\xi_3}=-\xi_3+r(q)$" src="Example_vehicle_on_path_eq04210100830532900493.png" style="width:98px;height:18px;"/>
    . The input
    <img alt="$u$" src="Example_vehicle_on_path_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    is the tangential velocity of the vehicle,
    <img alt="$\xi_1$" src="Example_vehicle_on_path_eq06194978143718946110.png" style="width:11px;height:14px;"/>
    and
    <img alt="$\xi_2$" src="Example_vehicle_on_path_eq06103566263685583416.png" style="width:11px;height:14px;"/>
    describe the vehicle's position on the plane, and
    <img alt="$\xi_3$" src="Example_vehicle_on_path_eq10644682288308611040.png" style="width:11px;height:14px;"/>
    is the vehicle's orientation angle. Also consider a switching controller attempting to keep the vehicle inside the boundaries of a track given by
    <img alt="$\{(\xi_1,\xi_2):-1\leq\xi_1\leq1\}$" src="Example_vehicle_on_path_eq14981024111633383902.png" style="width:146px;height:15px;"/>
    . A state
    <img alt="$q \in \{1,2\}$" src="Example_vehicle_on_path_eq17899250213745791504.png" style="width:60px;height:15px;"/>
    is used to define the modes of operation of the controller. When
    <img alt="$q=1$" src="Example_vehicle_on_path_eq12657942344642214691.png" style="width:33px;height:14px;"/>
    , the vehicle is traveling to the left, and when
    <img alt="$q=2$" src="Example_vehicle_on_path_eq16271342304716183105.png" style="width:33px;height:14px;"/>
    , the vehicle is traveling to the right. A logic variable
    <img alt="$r$" src="Example_vehicle_on_path_eq03659017738081218615.png" style="width:6px;height:7px;"/>
    is defined in order to steer the vehicle back inside the boundary. The state of the closed-loop system is given by
    <img alt="$x := [\xi^\top\ q]^\top$" src="Example_vehicle_on_path_eq12459504664319504242.png" style="width:75px;height:17px;"/>
    .
   </p>
   <h2 id="3">
    Mathematical Model
   </h2>
   <p>
    A model of such a closed-loop system is given by
   </p>
   <p>
    <img alt="$$ \begin{array}{l}
f(x,u) := \left[\begin{array}{c}
   u\cos(\xi_3) \\
   u\sin(\xi_3)\\
   -\xi_3+r(q) \\
   0
\end{array}\right] +
\left[\begin{array}{c}
  0 \\ 0 \\ 0 \\ 1
\end{array}\right] u, \quad
r(q) := \left\{\begin{array}{cc}
  \frac{3\pi}{4} &amp; \textrm{if } q=1 \\
  \frac{\pi}{4} &amp; \textrm{if } q=2 \\
\end{array}\right. \\ \\
C := \{(\xi, q, u)\in \mathbf{R}^{3}\times\{1,2\}\times \mathbf{R}\mid (\xi_1 \leq 1,\ q = 2) \textrm{ or } (\xi_1 \geq -1,\ q=1)\},
\\ \\
g(x,u) :=
\left\{\begin{array}{ll}
  \left[\begin{array}{c}
    \xi \\ 2
  \end{array}\right]
  &amp; \textrm{if } \xi_1\leq-1,\ q=1 \\ \\
  \left[\begin{array}{c}
    \xi \\ 1
  \end{array}\right]
  &amp; \textrm{if } \xi_1\geq 1,\ q=2,
\end{array} \right.
\\ \\
D := \{(\xi, q, u)\in \mathbf{R}^{3}\times\{1,2\} \times \mathbf{R}
                 \mid(\xi_1 \geq 1,\  q = 2) \textrm{ or } (\xi_1 \leq -1,\  q=1)\}
\end{array}$$" src="Example_vehicle_on_path_eq05194059885568694630.png" style="width:459px;height:246px;"/>
   </p>
   <h2 id="4">
    Simulink Model
   </h2>
   <p>
    The Simulink blocks for the hybrid system in this example are included below.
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
    <span class="comment">% Flow map for Vehicle Traveling on a Track</span>

    <span class="comment">% State</span>
    xi3 = x(3); <span class="comment">% Orientation angle</span>
    q = x(4);       

    <span class="comment">% q = 1 --&gt; going left</span>
    <span class="comment">% q = 2 --&gt; going right</span>
    <span class="keyword">if</span> q == 1
        r = 3*pi/4;
    <span class="keyword">elseif</span> q == 2
        r = pi/4;
    <span class="keyword">else</span>
        r = 0;
    <span class="keyword">end</span>

    xi1dot = u*cos(xi3);  <span class="comment">% Tangential velocity in x-direction</span>
    xi2dot = u*sin(xi3);  <span class="comment">% Tangential velocity in y-direction</span>
    xi3dot = -xi3 + r;    <span class="comment">% Angular velocity</span>
    qdot = 0;

    xdot = [xi1dot; xi2dot; xi3dot; qdot];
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
    <span class="comment">% Flow set for Vehicle Traveling on a Track</span>

    <span class="comment">% State</span>
    xi1 = x(1);      <span class="comment">%x-position</span>
    q = x(4);  

    <span class="comment">% q = 1 --&gt; going left</span>
    <span class="comment">% q = 2 --&gt; going right</span>
    <span class="keyword">if</span> ((xi1 &lt; 1) &amp;&amp; (q == 2)) || ((xi1 &gt; -1) &amp;&amp; (q == 1))  <span class="comment">% flow condition</span>
        inC = 1;  <span class="comment">% report flow</span>
    <span class="keyword">else</span> 
        inC = 0;   <span class="comment">% do not report flow</span>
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
<span class="keyword">function</span> xplus = g(x, u)
    <span class="comment">% Jump map for Vehicle Traveling on a Track</span>

    <span class="comment">% State</span>
    xi = x(1:3);

    <span class="comment">% q = 1 --&gt; going left</span>
    <span class="comment">% q = 2 --&gt; going right</span>
    q = x(4);  

    <span class="keyword">if</span> ((xi(1) &gt;= 1) &amp;&amp; (q == 2)) || ((xi(1) &lt;= -1) &amp;&amp; (q == 1))
       qplus = 3-q;
    <span class="keyword">else</span>
        qplus = q;
    <span class="keyword">end</span>

    xplus = [xi; qplus];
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
    <span class="comment">% Jump set indicator function for Vehicle Traveling on a Track</span>

    <span class="comment">% State</span>
    xi1 = x(1);      <span class="comment">%x-position</span>

    <span class="comment">% q = 1 --&gt; going left</span>
    <span class="comment">% q = 2 --&gt; going right</span>
    q = x(4);

    <span class="keyword">if</span> ((xi1 &gt;= 1) &amp;&amp; (q == 2)) || ((xi1 &lt;= -1) &amp;&amp; (q == 1))  <span class="comment">% jump condition</span>
        inD = 1;  <span class="comment">% report jump</span>
    <span class="keyword">else</span>
        inD = 0; <span class="comment">% do not report jump</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <h2 id="5">
    Example Output
   </h2>
   <p>
    A solution to the system above is plotted below with initial position
    <img alt="$(\xi_1,\xi_2)=(0,0)$" src="Example_vehicle_on_path_eq11432444098948978472.png" style="width:92px;height:15px;"/>
    , initial orientation angle
    <img alt="$\xi_3=\frac{\pi}{4}$" src="Example_vehicle_on_path_eq09804307883386936329.png" style="width:40px;height:16px;"/>
    radians,
    <tt>
     T=15
    </tt>
    ,
    <tt>
     J=10
    </tt>
    , and
    <tt>
     rule=1
    </tt>
    .
   </p>
   <img alt="" hspace="5" src="Example_vehicle_on_path_01.png" vspace="5"/>
   <p>
    The following plot depicts the trajectory of the vehicle.
   </p>
   <img alt="" hspace="5" src="Example_vehicle_on_path_02.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Example 1: Vehicle on Path with Boundaries
% In this example, a vehicle is controlled such that it moves along
% a path. 

%% 
% The files for this example are found in the <matlab:hybrid.internal.openHelp('MATLAB_packages') package>
% |hybrid.examples.vehicle_on_constrained_path|:
% 
% * <matlab:open('hybrid.examples.vehicle_on_constrained_path.initialize') initialize.m> 
% * <matlab:hybrid.examples.vehicle_on_constrained_path.vehicle_on_path vehicle_on_path.slx> 
% * <matlab:open('hybrid.examples.vehicle_on_constrained_path.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+vehicle_on_constrained_path')) |Examples\+hybrid\+examples\vehicle_on_constrained_path|>
% (clicking this link changes your working directory). 

%%
% Consider a vehicle modeled by a Dubins vehicle model
% with state vector $x=[\xi_1, \xi_2, \xi_3]^\top$ and with dynamics given by 
% $\dot{\xi_1}=u\cos{\xi_3}$, $\dot{\xi_2}=u\sin{\xi_3}$, and 
% $\dot{\xi_3}=-\xi_3+r(q)$. 
% The input $u$ is the tangential velocity of the vehicle, 
% $\xi_1$ and $\xi_2$ describe the vehicle's position on the plane, 
% and $\xi_3$ is the vehicle's orientation angle. 
% Also consider a switching controller attempting to keep the vehicle inside the 
% boundaries of a track given by $\{(\xi_1,\xi_2):-1\leq\xi_1\leq1\}$. 
% A state $q \in \{1,2\}$ is used to define the modes of operation of the controller. 
% When $q=1$, the vehicle is traveling to the left, and when $q=2$, 
% the vehicle is traveling to the right. 
% A logic variable $r$ is defined in order to steer the vehicle back inside the boundary. 
% The state of the closed-loop system is given by $x := [\xi^\top\ q]^\top$.
% 
%% Mathematical Model
% A model of such a closed-loop system is given by
% 
% $$ \begin{array}{l}
% f(x,u) := \left[\begin{array}{c}
%    u\cos(\xi_3) \\
%    u\sin(\xi_3)\\
%    -\xi_3+r(q) \\
%    0
% \end{array}\right] +
% \left[\begin{array}{c}
%   0 \\ 0 \\ 0 \\ 1
% \end{array}\right] u, \quad
% r(q) := \left\{\begin{array}{cc}
%   \frac{3\pi}{4} & \textrm{if } q=1 \\
%   \frac{\pi}{4} & \textrm{if } q=2 \\
% \end{array}\right. \\ \\
% C := \{(\xi, q, u)\in \mathbf{R}^{3}\times\{1,2\}\times \mathbf{R}\mid (\xi_1 \leq 1,\ q = 2) \textrm{ or } (\xi_1 \geq -1,\ q=1)\}, 
% \\ \\ 
% g(x,u) :=
% \left\{\begin{array}{ll}
%   \left[\begin{array}{c} 
%     \xi \\ 2 
%   \end{array}\right]
%   & \textrm{if } \xi_1\leq-1,\ q=1 \\ \\
%   \left[\begin{array}{c}
%     \xi \\ 1 
%   \end{array}\right]
%   & \textrm{if } \xi_1\geq 1,\ q=2,
% \end{array} \right.
% \\ \\ 
% D := \{(\xi, q, u)\in \mathbf{R}^{3}\times\{1,2\} \times \mathbf{R}
%                  \mid(\xi_1 \geq 1,\  q = 2) \textrm{ or } (\xi_1 \leq -1,\  q=1)\}
% \end{array}$$

% Run the initialization script.
hybrid.examples.vehicle_on_constrained_path.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.vehicle_on_constrained_path.vehicle_on_path');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, and x output by the simulation into a HybridArc object.
sol = HybridArc(t, j, x); %#ok<IJCL> (suppress a warning about 'j')

%% Simulink Model
% The Simulink blocks for the hybrid system in this example are included below.
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_1_5/f.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_1_5/C.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_1_5/g.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_1_5/D.m</include>
%

%% Example Output
% A solution to the system above is plotted below with
% initial position $(\xi_1,\xi_2)=(0,0)$, initial orientation angle 
% $\xi_3=\frac{\pi}{4}$ radians, |T=15|, |J=10|, and |rule=1|.

clf
subplot(3, 1, 1)
hpb = HybridPlotBuilder().color('matlab')...
    .legend('$\xi_1$', '$\xi_2$');
hpb.title('Position');
hpb.plotFlows(sol.select(1:2))
ylim('padded')

subplot(3, 1, 2)
hpb.legend('$\xi_3$');
hpb.title('Orientation Angle');
hpb.plotFlows(sol.select(3))
ylim('padded')

subplot(3, 1, 3)
hpb.legend('$q$').title('Mode').color('black');
hpb.plotFlows(sol.select(4))
ylim('padded')

%%
% The following plot depicts the trajectory of the vehicle.
clf
HybridPlotBuilder().xLabelFormat('$\\xi_{%d}$')...
    .plotPhase(sol.select(1:2))
ylim('tight')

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