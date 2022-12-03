<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    CPS Component: Finite State Machine
   </h1>
   <!--introduction-->
   <p>
    In this example, a finite state machine (FSM) is modeled in Simulink as a hybrid system with an input, where the input triggers the discrete transitions (or jumps).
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
       Example Output
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the package
    <tt>
     hybrid.examples.finite_state_machine
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.finite_state_machine.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.finite_state_machine.fsm">
       fsm.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.finite_state_machine.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+finite_state_machine'))">
     <tt>
      Examples\+hybrid\+examples\finite_state_machine
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    A
    <i>
     finite state machine
    </i>
    (FSM), also called a
    <i>
     deterministic finite automaton
    </i>
    (DFA) is a system with inputs, states, and outputs taking values from finite sets that are updated at discrete transitions (or jumps) triggered by its inputs. For a FSM with state
    <img alt="$q \in Q$" src="CPS_finite_state_machine_eq04041374037222419255.png" style="width:36px;height:14px;"/>
    and input
    <img alt="$u \in \Sigma,$" src="CPS_finite_state_machine_eq12683930039196951748.png" style="width:40px;height:14px;"/>
    the update mechanism at jumps is determined by the difference equation
   </p>
   <p>
    <img alt="$$
q^+ = \delta(q,u) \qquad (q,u) \in Q \times \Sigma
$$" src="CPS_finite_state_machine_eq13391842832525565440.png" style="width:196px;height:17px;"/>
   </p>
   <p>
    and the output of the system is
   </p>
   <p>
    <img alt="$$y = h(q) \qquad q \in Q.$$" src="CPS_finite_state_machine_eq10376677514656755465.png" style="width:123px;height:15px;"/>
   </p>
   <p>
    The FSM system is modeled as a hybrid system with the following data:
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
f(q,u):=\left[\begin{array}{c}
   0 \\
   0
 \end{array}\right],
   &amp; C := \{ (q,u) \in Q \times \Sigma \mid \delta(q, u) = q \}
\\
g(q,u):= \delta(q, u) = \left[ \begin{array}{c}
                   u_{1} + u_2 \\ u_1 - u_{2}
               \end{array}\right],
   &amp; D: = \{ (q,u) \in Q \times \Sigma \mid \delta(q, u) \neq q\}
\\
  y:= h(q) = q
\end{array}$$" src="CPS_finite_state_machine_eq05223636958638552333.png" style="width:443px;height:87px;"/>
   </p>
   <p>
    where the state is given by
    <img alt="$q = (q_{1}, q_{2})\in Q := \{0, 1, 2\}\times \{-1, 0, 1\}$" src="CPS_finite_state_machine_eq03654914364454243773.png" style="width:250px;height:15px;"/>
    and the input is given by
    <img alt="$u = (u_{1}, u_{2})\in \Sigma := \{0, 1\}\times \{0, 1\}$" src="CPS_finite_state_machine_eq10929990110537008256.png" style="width:215px;height:15px;"/>
    .
   </p>
   <h2 id="3">
    Steps to Run Model
   </h2>
   <p>
    The following procedure is used to simulate this example using the model in the file
    <tt>
     FSM_example.slx
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      Open
      <a href="matlab:hybrid.examples.finite_state_machine.fsm">
       <tt>
        hybrid.examples.finite_state_machine.fsm.slx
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
    The following diagram shows the Simulink model of the FSM. When the Simulink model is open, the blocks can be viewed and modified by double clicking on them.
   </p>
   <img alt="" hspace="5" src="CPS_finite_state_machine_01.png" vspace="5"/>
   <p>
    The interior of the
    <tt>
     FSM
    </tt>
    block is shown here.
   </p>
   <img alt="" hspace="5" src="CPS_finite_state_machine_02.png" vspace="5"/>
   <p>
    The functions used to define
    <img alt="$g, C,$" src="CPS_finite_state_machine_eq16029338072191857546.png" style="width:28px;height:14px;"/>
    and
    <img alt="$D$" src="CPS_finite_state_machine_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    in the
    <tt>
     FSM
    </tt>
    blocks are included below. When using the finite state machine block, these functions should be modified to in accordance with the system being modeled.
   </p>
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
<span class="keyword">function</span> inC  = C(q, u) 
    <span class="comment">% Flow set indicator function for finite state machine.</span>
    qplus = zeros(size(q)); <span class="comment">% dynamics of the q state, e.g.,     qplus(1) = u(1)+u(2);</span>
    qplus(1) = u(1) + u(2);
    qplus(2) = u(1) - u(2);
    <span class="keyword">if</span> q(1)==qplus(1) &amp;&amp; q(2)==qplus(2)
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
<span class="keyword">function</span> qplus = g(q, u)
    <span class="comment">% Jump map for finite state machine.</span>
    qplus = zeros(size(q));
    qplus(1) = u(1) + u(2);
    qplus(2) = u(1) - u(2);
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
<span class="keyword">function</span> inD  = D(q, u) 
    <span class="comment">% Jump set indicator for finite state machine.</span>

    qplus = zeros(size(q)); <span class="comment">% dynamics of the q state e.g., </span>
    qplus(1) = u(1) + u(2);
    qplus(2) = u(1) - u(2);
    <span class="keyword">if</span> q(1)==qplus(1) &amp;&amp; q(2)==qplus(2)
        inD = 0; <span class="comment">% do not report jump</span>
    <span class="keyword">else</span>
        inD = 1; <span class="comment">% report jump</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <h2 id="7">
    Example Output
   </h2>
   <p>
    Let the input function be
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
u_{1}(t,u):=\left\{\begin{array}{ll}
   1 &amp; \textrm{if } t\in[2k,\ 2k + 0.4) = [0, 0.4) \cup [2, 2.4) \cup \cdots \\
   0 &amp; \textrm{otherwise} \\
 \end{array}\right., \\ \\
u_{2}(t,u):=\left\{\begin{array}{ll}
   1 &amp; \textrm{if } t\in[3k + 1,\ 3k + 1.6) = [1, 1.6) \cup [4, 4.6) \cup \cdots\\
   0 &amp; \textrm{otherwise} \\
 \end{array}\right.
\end{array}
$$" src="CPS_finite_state_machine_eq18081040844457663275.png" style="width:414px;height:89px;"/>
   </p>
   <p>
    for all
    <img alt="$k\in \mathbf{N}$" src="CPS_finite_state_machine_eq13415473050769206977.png" style="width:38px;height:11px;"/>
    .
   </p>
   <img alt="" hspace="5" src="CPS_finite_state_machine_03.png" vspace="5"/>
   <p>
    The solution to the FSM system from
    <img alt="$x(0,0)=[0,0]^\top$" src="CPS_finite_state_machine_eq08646199085733415159.png" style="width:97px;height:17px;"/>
    and with
    <tt>
     T=10
    </tt>
    ,
    <tt>
     J=20
    </tt>
    ,
    <tt>
     rule=1
    </tt>
    shows the mode transition of the FSM system. By comparing with the prior figure, we see that
    <img alt="$q_1 = u_1 + u_2$" src="CPS_finite_state_machine_eq02580764731245609765.png" style="width:77px;height:12px;"/>
    and
    <img alt="$q_2 = u_1 - u_1,$" src="CPS_finite_state_machine_eq11134534023308736778.png" style="width:82px;height:10px;"/>
    as expected.
   </p>
   <img alt="" hspace="5" src="CPS_finite_state_machine_04.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% CPS Component: Finite State Machine
% In this example, a finite state machine (FSM) is 
% modeled in Simulink as a hybrid system with an input, where the input
% triggers the discrete transitions (or jumps).

%% 
% The files for this example are found in the package
% |hybrid.examples.finite_state_machine|:
% 
% * <matlab:open('hybrid.examples.finite_state_machine.initialize') initialize.m> 
% * <matlab:hybrid.examples.finite_state_machine.fsm fsm.slx> 
% * <matlab:open('hybrid.examples.finite_state_machine.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+finite_state_machine')) |Examples\+hybrid\+examples\finite_state_machine|>
% (clicking this link changes your working directory). 

%% Mathematical Model
% A _finite state machine_ (FSM), also called a _deterministic finite automaton_ (DFA) is a system with
% inputs, states, and outputs taking values from finite sets that are updated at discrete transitions (or jumps)
% triggered by its inputs. 
% For a FSM with state $q \in Q$ and input $u \in \Sigma,$ the update mechanism
% at jumps is determined by the difference equation 
% 
% $$
% q^+ = \delta(q,u) \qquad (q,u) \in Q \times \Sigma
% $$
% 
% and the output of the system is 
% 
% $$y = h(q) \qquad q \in Q.$$
% 
% The FSM system is modeled as a hybrid system with the following data: 
% 
% $$\begin{array}{ll}
% f(q,u):=\left[\begin{array}{c}
%    0 \\
%    0
%  \end{array}\right],
%    & C := \{ (q,u) \in Q \times \Sigma \mid \delta(q, u) = q \} 
% \\ 
% g(q,u):= \delta(q, u) = \left[ \begin{array}{c} 
%                    u_{1} + u_2 \\ u_1 - u_{2}
%                \end{array}\right],
%    & D: = \{ (q,u) \in Q \times \Sigma \mid \delta(q, u) \neq q\} 
% \\ 
%   y:= h(q) = q
% \end{array}$$
%
% where the state is given by $q = (q_{1}, q_{2})\in Q := \{0, 1, 2\}\times \{-1, 0, 1\}$ 
% and the input is given by $u = (u_{1}, u_{2})\in \Sigma := \{0, 1\}\times \{0, 1\}$.
%% Steps to Run Model
% 
% The following procedure is used to simulate this example using the model in the file |FSM_example.slx|:
% 
% * Open
% <matlab:hybrid.examples.finite_state_machine.fsm |hybrid.examples.finite_state_machine.fsm.slx|> 
% in Simulink (clicking this link changes your working directory and opens the model).   
% * Double-click the block labeled _Double Click to Initialize_.
% * To start the simulation, click the _run_ button or select |Simulation>Run|.
% * Once the simulation finishes, click the block labeled _Double Click to Plot
% Solutions_. Several plots of the computed solution will open.

% Run the initialization script.
hybrid.examples.finite_state_machine.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.finite_state_machine.fsm');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, and x output by the simulation into a HybridArc object.
sol = HybridArc(t, j, x); %#ok<IJCL> (suppress a warning about 'j')

%% Simulink Model
% The following diagram shows the Simulink model of the FSM.
% When the Simulink model is open, the blocks can be viewed and modified by
% double clicking on them.

% Open .slx model. A screenshot of the subsystem will be
% automatically included in the published document.
model_path = 'hybrid.examples.finite_state_machine.fsm';
open_system(which(model_path))

%%
% The interior of the |FSM| block is shown here. 
open_system('fsm/FSM', 'force') % the 'force' option looks inside the mask.
snapnow
close_system('fsm');

%%
% The functions used to define $g, C,$ and $D$ in the |FSM| blocks 
% are included below. When using the finite state machine block, these functions
% should be modified to in accordance with the system being modeled.
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_FSM/C.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_FSM/g.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_FSM/D.m</include>

%% Example Output
% Let the input function be 
% 
% $$\begin{array}{ll}
% u_{1}(t,u):=\left\{\begin{array}{ll}
%    1 & \textrm{if } t\in[2k,\ 2k + 0.4) = [0, 0.4) \cup [2, 2.4) \cup \cdots \\
%    0 & \textrm{otherwise} \\
%  \end{array}\right., \\ \\
% u_{2}(t,u):=\left\{\begin{array}{ll}
%    1 & \textrm{if } t\in[3k + 1,\ 3k + 1.6) = [1, 1.6) \cup [4, 4.6) \cup \cdots\\
%    0 & \textrm{otherwise} \\
%  \end{array}\right.
% \end{array}
% $$
% 
% for all $k\in \mathbf{N}$.
clf
input = HybridArc(t, j, vs); %#ok<IJCL> 
% stairs(vs)
HybridPlotBuilder().subplots('on')...
    .color('matlab')...
    .jumpMarker('none')...
    .labels('$u_{1}$', '$u_{2}$')...
    .legend('$u_{1}$', '$u_{2}$')...
    .configurePlots(@(ax, ndx) ylim(ax, 'padded'))...
    .plotFlows(input)

%%
% The solution to the FSM system from $x(0,0)=[0,0]^\top$ and with
% |T=10|, |J=20|, |rule=1| shows the mode transition of the FSM system.
% By comparing with the prior figure, we see that $q_1 = u_1 + u_2$ and 
% $q_2 = u_1 - u_1,$ as expected. 

clf
HybridPlotBuilder().subplots('on')...
    .labels('$q_{1}$', '$q_{2}$')...
    .legend({'$q_{1}$', '$q_{2}$'}, 'Location', 'best')...
    .configurePlots(@(ax, ndx) ylim(ax, 'padded'))...
    .plotFlows(sol)

%% 

% Clean up. It's important to include an empty line before this comment so it's
% not included in the HTML. 

% Restore warning.
warning('on','Simulink:Commands:LoadingOlderModel') % Renable warning.

% Navigate to the doc/ directory so that code is correctly included with
% "<include>src/...</include>" commands.
cd(hybrid.getFolderLocation('doc')) 

##### SOURCE END #####
-->
 </body>
</html>