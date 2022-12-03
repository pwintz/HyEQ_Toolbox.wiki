<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    CPS Component: Zero-Order Hold (ZOH)
   </h1>
   <!--introduction-->
   <p>
    A zero-order hold (ZOH) converts a digital signal at its input into an analog signal at its output. Its output is updated at discrete time instants, typically periodically, and held constant in between updates, until new information is available at the next sampling time. In this example, a ZOH model is modeled in Simulink as a hybrid system with an input, where the input is the signal to sample.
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
      <a href="#6">
       Example Output
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the package
    <tt>
     hybrid.examples.zero_order_hold
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.zero_order_hold.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.zero_order_hold.zoh">
       zoh.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.zero_order_hold.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+zero_order_hold'))">
     <tt>
      Examples\+hybrid\+examples\zero_order_hold
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    The ZOH system is modeled as a hybrid system with the following data:
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
f(q,u):=\left[\begin{array}{c}
  0 \\
  0 \\
  1
 \end{array}\right],
   &amp; C := \{ (x,u) \mid \tau\in [0, T^{*}_{s}] \} \\ \\
g(x,u):= \left[ \begin{array}{c}
                   u \\
                   0
               \end{array}\right],
   &amp; D: = \{ (x,u) \mid \tau_{s} \geq T^{*}_{s}\}
\end{array}$$" src="CPS_zero_order_hold_eq02589039645434562024.png" style="width:289px;height:106px;"/>
   </p>
   <p>
    <img alt="$$
  y = h(x) := x
$$" src="CPS_zero_order_hold_eq09792175221552868309.png" style="width:86px;height:15px;"/>
   </p>
   <p>
    where the input and the state are given by
    <img alt="$u \in \mathbf{R}^{2}$" src="CPS_zero_order_hold_eq16824149163767374175.png" style="width:43px;height:14px;"/>
    , and
    <img alt="$x = (m_{s}, \tau_{s})\in \mathbf{R}\times \mathbf{R}^{2}$" src="CPS_zero_order_hold_eq09678280420298532361.png" style="width:142px;height:17px;"/>
    , respectively.
   </p>
   <h2 id="3">
    Steps to Run Model
   </h2>
   <p>
    The following procedure is used to simulate this example using the model in the file
    <tt>
     zoh.slx
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      Open
      <a href="matlab:hybrid.examples.zero_order_hold.zoh">
       <tt>
        zoh.slx
       </tt>
      </a>
      in Simulink (clicking this link changes your working directory and opens the model).
     </li>
     <li>
      Double-click the block labeled
      <i>
       Double Click to Initialize
      </i>
      .
     </li>
     <li>
      To start the simulation, click the
      <i>
       run
      </i>
      button or select
      <tt>
       Simulation&gt;Run
      </tt>
      .
     </li>
     <li>
      Once the simulation finishes, click the block labeled
      <i>
       Double Click to Plot Solutions
      </i>
      . Several plots of the computed solution will open.
     </li>
    </ul>
   </div>
   <h2 id="4">
    Simulink Model
   </h2>
   <p>
    The following diagram shows the Simulink model of the ZOH. When the Simulink model is open, the blocks can be viewed and modified by double clicking on them. To look inside the ZOH block, click the down arrow in the lower-left corner of the block or open the block's context menu and select Mask &gt; Look under mask.
   </p>
   <img alt="" hspace="5" src="CPS_zero_order_hold_01.png" vspace="5"/>
   <p>
    The functions used to define
    <img alt="$(f, g, C, D)$" src="CPS_zero_order_hold_eq10889261396332481658.png" style="width:67px;height:15px;"/>
    within the ZOH block are included below.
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
<span class="keyword">function</span> xdot = f(x, vs)
    <span class="comment">% Flow map for zero-order hold.</span>
    tau_dot = 1; 
    xdot = zeros(size(x)); <span class="comment">% All entries zero, except tau_dot</span>
    xdot(end) = tau_dot;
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
<span class="keyword">function</span> inC  = C(x, vs, sample_time) 
    <span class="comment">% Flow set indicator function zero-order hold.</span>
    tau = x(end); <span class="comment">% Timer state</span>
    <span class="keyword">if</span> tau&gt;=0 &amp;&amp; tau &lt;= sample_time
        inC = 1; <span class="comment">% report flow</span>
    <span class="keyword">elseif</span> tau &gt; sample_time
        inC = 0; <span class="comment">% do not report flow</span>
    <span class="keyword">else</span>
        inC = 0;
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
<span class="keyword">function</span> xplus = g(x, vs)
    <span class="comment">% Jump map for zero-order hold.</span>
    msplus = vs; <span class="comment">% output = measured input</span>
    tau_splus = 0; <span class="comment">% Timer tau_s</span>
    xplus = [msplus; tau_splus];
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
<span class="keyword">function</span> inD  = D(x, vs, sample_time) 
    <span class="comment">% Jump set indicator function for zero-order hold.</span>
    tau_s = x(end); <span class="comment">% timer state</span>
    <span class="keyword">if</span> tau_s&gt;=0 &amp;&amp; tau_s&lt;= sample_time
        inD = 0; <span class="comment">% do not report jump</span>
    <span class="keyword">elseif</span> tau_s&gt; sample_time
        inD = 1; <span class="comment">% report jump</span>
    <span class="keyword">else</span>
        inD = 0;
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <h2 id="6">
    Example Output
   </h2>
   <p>
    In this example, a signal is generated by the
    [[bouncing ball system|Example_1_3]]
    with the height of the platorm chosen to be constant, equal to
    <img alt="$0.2$" src="CPS_zero_order_hold_eq15650479663930515762.png" style="width:18px;height:10px;"/>
    . The signal is then passed through a ZOH block. The initial state of the bouncing ball system is
    <img alt="$[1, 0]^\top$" src="CPS_zero_order_hold_eq17669806729471859242.png" style="width:36px;height:17px;"/>
    . The solution to the ZOH system from
    <img alt="$x(0,0)=[1, 0, 0]^\top$" src="CPS_zero_order_hold_eq02381487534908677460.png" style="width:111px;height:17px;"/>
    and with
    <tt>
     T=10
    </tt>
    ,
    <tt>
     J=100
    </tt>
    ,
    <tt>
     rule=1
    </tt>
    shows the output signal after the ZOH process.
   </p>
   <img alt="" hspace="5" src="CPS_zero_order_hold_02.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% CPS Component: Zero-Order Hold (ZOH)
% A zero-order hold (ZOH) converts a digital signal at its input into an analog signal at
% its output. Its output is updated at discrete time instants, typically
% periodically, and held constant in between updates, until new information
% is available at the next sampling time.
% In this example, a ZOH model is modeled in Simulink as a hybrid system 
% with an input, where the input is the signal to sample.

%% 
% The files for this example are found in the package
% |hybrid.examples.zero_order_hold|:
% 
% * <matlab:open('hybrid.examples.zero_order_hold.initialize') initialize.m> 
% * <matlab:hybrid.examples.zero_order_hold.zoh zoh.slx> 
% * <matlab:open('hybrid.examples.zero_order_hold.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+zero_order_hold')) |Examples\+hybrid\+examples\zero_order_hold|>
% (clicking this link changes your working directory). 

%% Mathematical Model
% 
% The ZOH system is modeled as a hybrid system
% with the following data: 
% 
% $$\begin{array}{ll}
% f(q,u):=\left[\begin{array}{c}
%   0 \\
%   0 \\
%   1
%  \end{array}\right],
%    & C := \{ (x,u) \mid \tau\in [0, T^{*}_{s}] \} \\ \\
% g(x,u):= \left[ \begin{array}{c} 
%                    u \\ 
%                    0
%                \end{array}\right],
%    & D: = \{ (x,u) \mid \tau_{s} \geq T^{*}_{s}\}
% \end{array}$$
%
% $$
%   y = h(x) := x
% $$
%
% 
% where the input and the state are given by $u \in \mathbf{R}^{2}$, and $x = (m_{s}, \tau_{s})\in \mathbf{R}\times \mathbf{R}^{2}$, respectively.
%% Steps to Run Model
% 
% The following procedure is used to simulate this example using the model in the file |zoh.slx|:
% 
% * Open
% <matlab:hybrid.examples.zero_order_hold.zoh |zoh.slx|> 
% in Simulink (clicking this link changes your working directory and opens the model).   
% * Double-click the block labeled _Double Click to Initialize_.
% * To start the simulation, click the _run_ button or select |Simulation>Run|.
% * Once the simulation finishes, click the block labeled _Double Click to Plot
% Solutions_. Several plots of the computed solution will open.
% 

% Run the initialization script.
hybrid.examples.zero_order_hold.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.zero_order_hold.zoh');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, and x output by the simulation into a HybridArc object.
sol_zoh = HybridArc(t, j, x); %#ok<IJCL> (suppress a warning about 'j')

% Convert the values t, j, and the input to ZOH x1 into a HybridArc object.
sol_input = HybridArc(t1, j1, x1);

%% Simulink Model
% The following diagram shows the Simulink model of the ZOH.
% When the Simulink model is open, the blocks can be viewed and modified by
% double clicking on them. To look inside the ZOH block, click the down arrow in
% the lower-left corner of the block or open the block's context menu and select
% Mask > Look under mask.

% Open .slx model. A screenshot of the subsystem will be
% automatically included in the published document.
model_path = 'hybrid.examples.zero_order_hold.zoh';
open_system(which(model_path))

%%
% The functions used to define $(f, g, C, D)$ within the ZOH block are included below.
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_ZOH/f.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_ZOH/C.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_ZOH/g.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_ZOH/D.m</include>

%% Example Output
% In this example, a signal is generated by the 
% <matlab:hybrid.internal.openHelp('Example_1_3') bouncing ball system> 
% with the height of the platorm chosen to be constant, equal to $0.2$.
% The signal is then passed through a ZOH block.
% The initial state of the bouncing ball system is $[1, 0]^\top$. The solution to
% the ZOH system from $x(0,0)=[1, 0, 0]^\top$ and with |T=10|, |J=100|, |rule=1| shows
% the output signal after the ZOH process.

clf
hpb = HybridPlotBuilder().subplots('on');
hold on
hpb.legend('ZOH input', 'ZOH input')...
    .color('green')...
    .plotFlows(sol_input);
hpb.legend('ZOH output', 'ZOH output')...
    .color('blue')...
    .plotFlows(sol_zoh.select(1:2));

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