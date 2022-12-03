<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Example 3: Sample-and-hold Feedback Control for a Continuous-time Plant
   </h1>
   <!--introduction-->
   <p>
    In this example, a continuous-time plant is controlled by a digital controller using sample-and-hold digital-to-analog converter.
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
       Continuous-Time Plant
      </a>
     </li>
     <li>
      <a href="#6">
       Example output
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the
    [[package|MATLAB_packages]]
    <tt>
     hybrid.examples.zoh_feedback_control
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.zoh_feedback_control.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.zoh_feedback_control.zoh_feedback">
       zoh_feedback.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.zoh_feedback_control.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+zoh_feedback_control'))">
     <tt>
      Examples\+hybrid\+examples\zoh_feedback_control
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <p>
    Consider a physical process modeled as a linear system of the form
    <img alt="$\dot x = Ax + Bu$" src="Example_zoh_feedback_control_eq03011980217370588208.png" style="width:86px;height:13px;"/>
    , defined below. The algorithm (static gain) uses measurements of its output and controls the input of the physical process with the goal of steering its state to zero.
   </p>
   <p>
    Suppose the sampling device is ideal and that the signals are connected to the plant via a Digital-to-analog converter (DAC) modeled as follows. The digital signals in the cyber components need to be converted to analog signals for their use in the physical world. A DAC performs such a task by converting digital signals into analog equivalents. One of the most common models for a DAC is the zero-order hold model (ZOH). In simple terms, a ZOH converts a digital signal at its input into an analog signal at its output. Its output is updated at discrete time instants, typically periodically, and held constant in between updates, until new information is available at the next sampling time. We will model DACs as ZOH devices with similar dynamics. Let
    <img alt="$\tau_{h}\in\mathbf{R}_{\geq 0}$" src="Example_zoh_feedback_control_eq17083430339725059670.png" style="width:57px;height:14px;"/>
    be the timer state,
    <img alt="$m_h \in R^{rC}$" src="Example_zoh_feedback_control_eq13502358304731315713.png" style="width:62px;height:15px;"/>
    be the sample state (note that the value of
    <img alt="$h$" src="Example_zoh_feedback_control_eq16410644637423230129.png" style="width:8px;height:11px;"/>
    indicates the number of DACs in the interface), and
    <img alt="$v_h \in R^{rC}$" src="Example_zoh_feedback_control_eq12073685860189526839.png" style="width:56px;height:15px;"/>
    be the inputs of the DAC. Its operation is as follows. When
    <img alt="$\tau_h \leq 0$" src="Example_zoh_feedback_control_eq03605479010323334855.png" style="width:40px;height:13px;"/>
    , the timer state is reset to
    <img alt="$\tau_r$" src="Example_zoh_feedback_control_eq01503951237943575636.png" style="width:11px;height:9px;"/>
    and the sample state is updated with
    <img alt="$v_h$" src="Example_zoh_feedback_control_eq04076258683792126344.png" style="width:13px;height:10px;"/>
    (usually the output of an embedded computer), where
    <img alt="$\tau_r \in [T_{min} , T_{max}]$" src="Example_zoh_feedback_control_eq04805292596564935106.png" style="width:101px;height:15px;"/>
    is a random variable that models the time in-between communication instants and
    <img alt="$T_{min} \leq T_{max}$" src="Example_zoh_feedback_control_eq15146536484226808851.png" style="width:76px;height:13px;"/>
    .
   </p>
   <p>
    A model that captures this mechanism is given by
    <img alt="$\dot\tau_h = -1, \dot m _h = 0$" src="Example_zoh_feedback_control_eq05089528731367012572.png" style="width:104px;height:14px;"/>
    when
    <img alt="$\tau_h \in [T_{min},T_{max}]$" src="Example_zoh_feedback_control_eq01735295448081071259.png" style="width:102px;height:15px;"/>
    and
    <img alt="$\tau_h^+ = \tau_h, m _h^+ = v_h$" src="Example_zoh_feedback_control_eq17896731422462377606.png" style="width:110px;height:18px;"/>
    when
    <img alt="$\tau_h \leq T_{min}.$" src="Example_zoh_feedback_control_eq06332872417265631421.png" style="width:64px;height:13px;"/>
   </p>
   <h2 id="3">
    Mathematical Model
   </h2>
   <p>
    <h3>
     Physical Plant
    </h3>
   </p>
   <p>
    <img alt="$$\left\{\begin{array}{ll}
f_P(x,u):= Ax + Bu, &amp; C_P := \mathbf{R}^{2} \times \mathbf{R}^{2} \\ \\
g_P(x,u):=x, &amp; D_P: = \emptyset, \\ \\
y = h(x) := x,
\end{array}\right.$$" src="Example_zoh_feedback_control_eq07235662108604496272.png" style="width:266px;height:89px;"/>
   </p>
   <p>
    where
    <img alt="$x = (x_1,x_2)\in\mathbf{R}^{2}$" src="Example_zoh_feedback_control_eq06133246216895285221.png" style="width:110px;height:17px;"/>
    ,
    <img alt="$u \in\mathbf{R}$" src="Example_zoh_feedback_control_eq05089054694770857944.png" style="width:39px;height:11px;"/>
    , and
   </p>
   <p>
    <img alt="$$\begin{array}{lll}
A := \left[\begin{array}{cc}
   0 &amp; 1 \\
   0 &amp; -b/m
 \end{array}\right] \in \mathbf{R}^{2 \times 2}, &amp;
B := \left[\begin{array}{c}
  1  \\ 1/m
 \end{array}\right] \in \mathbf{R}^{1 \times 2}.
\end{array}$$" src="Example_zoh_feedback_control_eq02660040172848141326.png" style="width:339px;height:36px;"/>
   </p>
   <p>
    <h3>
     Analog-to-digital converter (ADC)
    </h3>
   </p>
   <p>
    <img alt="$$\left\{\begin{array}{ll}
f(x,u):=\left[\begin{array}{c}
   0 \\
   0 \\
   1
 \end{array}\right],
   &amp; C := \{ (x,u) \mid \tau_s \in [0,T_s^*]\} \\ \\
g(x,u):=\left[ \begin{array}{c}
                   u \\
                   0
               \end{array}\right],
   &amp; D: = \{ (x,u) \mid \tau_s \geq [0,T_s^*]\}, \\ \\
y = h(x) := x,
\end{array}\right.$$" src="Example_zoh_feedback_control_eq01589986624542404179.png" style="width:319px;height:142px;"/>
   </p>
   <p>
    where
    <img alt="$x = (m_s,\tau_s) \in \mathbf{R}^2 \times \mathbf{R}$" src="Example_zoh_feedback_control_eq03436435194073626170.png" style="width:143px;height:17px;"/>
    , and
    <img alt="$u\in \mathbf{R}$" src="Example_zoh_feedback_control_eq05690941333370015068.png" style="width:39px;height:11px;"/>
    .
   </p>
   <p>
    <h3>
     Zero-Order Hold (ZOH)
    </h3>
   </p>
   <p>
    <img alt="$$\left\{\begin{array}{ll}
f(x,u):=\left[\begin{array}{c}
   0 \\
   1
 \end{array}\right],
   &amp; C := \{ (x,u) \mid \tau_s \in [0,T_s^*]\} \\ \\
g(x,u):=\left[ \begin{array}{c}
                   u \\
                   0
               \end{array}\right],
   &amp; D: = \{ (x,u) \mid \tau_s \geq [0,T_s^*]\}, \\ \\
y = h(x) := x,
\end{array}\right.$$" src="Example_zoh_feedback_control_eq13202200264644056341.png" style="width:315px;height:124px;"/>
   </p>
   <p>
    where
    <img alt="$x = (m_s,\tau_s) \in \mathbf{R} \times \mathbf{R}$" src="Example_zoh_feedback_control_eq08328942518016320793.png" style="width:138px;height:15px;"/>
    , and
    <img alt="$u\in \mathbf{R}$" src="Example_zoh_feedback_control_eq05690941333370015068.png" style="width:39px;height:11px;"/>
    .
   </p>
   <h2 id="4">
    Simulink Model
   </h2>
   <p>
    The Simulink model of the interconnection between the models of the physical process, the sampling device, and the DAC is shown below. In particular, the output of the DAC is connected to the input
    <tt>
     u
    </tt>
    of the physical process by a matrix gain
    <tt>
     K
    </tt>
    , while the input
    <tt>
     v
    </tt>
    of the finite state machine is equal to the output
    <tt>
     y
    </tt>
    of the physical process at every sampling instant.
   </p>
   <img alt="" hspace="5" src="Example_zoh_feedback_control_01.png" vspace="5"/>
   <h2 id="5">
    Continuous-Time Plant
   </h2>
   <p>
    The Simulink blocks for the plant subsystem in this example are included below.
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
    <span class="comment">% Flow map for plant.</span>
    <span class="comment">% parameters: [A,B,C,K'];</span>
    A = parameters(:,1:2);
    B = parameters(:,3);    
    xdot = A*x + B*u;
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
<span class="keyword">function</span> v  = C(x, u) 
    <span class="comment">% Flow set inidicator function for plant.</span>
    v = 1; <span class="comment">% report flow</span>
<span class="keyword">end</span>

</pre>
   <p>
    The ADC and ZOH blocks are described in
    [[Analog-to-Digital Converter|CPS_analog_to_digital_converter]]
    and
    [[Zero-Order Hold|CPS_zero_order_hold]]
    .
   </p>
   <h2 id="6">
    Example output
   </h2>
   <p>
    A solution to the system in this example is plotted below.
   </p>
   <img alt="" hspace="5" src="Example_zoh_feedback_control_02.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Example 3: Sample-and-hold Feedback Control for a Continuous-time Plant
% In this example, a continuous-time plant is controlled by a digital controller using
% sample-and-hold digital-to-analog converter.
%% 
% The files for this example are found in the <matlab:hybrid.internal.openHelp('MATLAB_packages') package>
% |hybrid.examples.zoh_feedback_control|:
% 
% * <matlab:open('hybrid.examples.zoh_feedback_control.initialize') initialize.m> 
% * <matlab:hybrid.examples.zoh_feedback_control.zoh_feedback zoh_feedback.slx> 
% * <matlab:open('hybrid.examples.zoh_feedback_control.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+zoh_feedback_control')) |Examples\+hybrid\+examples\zoh_feedback_control|>
% (clicking this link changes your working directory). 
%%
% Consider a physical process modeled as a linear system of the form 
% $\dot x = Ax + Bu$, defined below. 
% The algorithm (static gain) uses measurements of its output and
% controls the input of the physical process with the goal of steering its state to zero. 
% 
% Suppose the sampling device is ideal and that the signals 
% are connected to the plant via a Digital-to-analog converter (DAC) modeled as follows. The digital
% signals in the cyber components need to be converted to analog signals for their use in the physical world. 
% A DAC performs such a task by converting digital signals into analog equivalents.
% One of the most common models for a DAC is the zero-order hold model (ZOH). In simple terms, a ZOH
% converts a digital signal at its input into an analog signal at its output. Its output is updated at discrete
% time instants, typically periodically, and held constant in between updates, until new information is available
% at the next sampling time. We will model DACs as ZOH devices with similar dynamics. 
% Let $\tau_{h}\in\mathbf{R}_{\geq 0}$ be
% the timer state, $m_h \in R^{rC}$ be the sample state (note that the value of $h$ indicates the number of DACs in
% the interface), and $v_h \in R^{rC}$ be the inputs of the DAC. Its operation is as follows. When $\tau_h \leq 0$, the timer
% state is reset to $\tau_r$ and the sample state is updated with $v_h$ (usually the output of an embedded computer),
% where $\tau_r \in [T_{min} , T_{max}]$ is a random variable that models the time in-between communication instants and
% $T_{min} \leq T_{max}$.
% 
% A model that captures this mechanism is given by 
% $\dot\tau_h = -1, \dot m _h = 0$ when $\tau_h \in [T_{min},T_{max}]$ and 
% $\tau_h^+ = \tau_h, m _h^+ = v_h$ when $\tau_h \leq T_{min}.$

%% Mathematical Model
% <html><h3>Physical Plant</h3></html>
%
% $$\left\{\begin{array}{ll}
% f_P(x,u):= Ax + Bu, & C_P := \mathbf{R}^{2} \times \mathbf{R}^{2} \\ \\
% g_P(x,u):=x, & D_P: = \emptyset, \\ \\
% y = h(x) := x,
% \end{array}\right.$$
%
% where $x = (x_1,x_2)\in\mathbf{R}^{2}$, $u \in\mathbf{R}$, and
%
% $$\begin{array}{lll}
% A := \left[\begin{array}{cc}
%    0 & 1 \\
%    0 & -b/m
%  \end{array}\right] \in \mathbf{R}^{2 \times 2}, & 
% B := \left[\begin{array}{c}
%   1  \\ 1/m
%  \end{array}\right] \in \mathbf{R}^{1 \times 2}. 
% \end{array}$$
%
% <html><h3>Analog-to-digital converter (ADC)</h3></html>
% 
% $$\left\{\begin{array}{ll}
% f(x,u):=\left[\begin{array}{c}
%    0 \\
%    0 \\
%    1
%  \end{array}\right],
%    & C := \{ (x,u) \mid \tau_s \in [0,T_s^*]\} \\ \\
% g(x,u):=\left[ \begin{array}{c} 
%                    u \\
%                    0 
%                \end{array}\right],
%    & D: = \{ (x,u) \mid \tau_s \geq [0,T_s^*]\}, \\ \\
% y = h(x) := x,
% \end{array}\right.$$
%
% where $x = (m_s,\tau_s) \in \mathbf{R}^2 \times \mathbf{R}$, and
% $u\in \mathbf{R}$.
% 
% <html><h3>Zero-Order Hold (ZOH)</h3></html>
% 
% $$\left\{\begin{array}{ll}
% f(x,u):=\left[\begin{array}{c}
%    0 \\
%    1
%  \end{array}\right],
%    & C := \{ (x,u) \mid \tau_s \in [0,T_s^*]\} \\ \\
% g(x,u):=\left[ \begin{array}{c} 
%                    u \\
%                    0 
%                \end{array}\right],
%    & D: = \{ (x,u) \mid \tau_s \geq [0,T_s^*]\}, \\ \\
% y = h(x) := x,
% \end{array}\right.$$
%
% where $x = (m_s,\tau_s) \in \mathbf{R} \times \mathbf{R}$, and
% $u\in \mathbf{R}$.
% 

% Run the initialization script.
hybrid.examples.zoh_feedback_control.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.zoh_feedback_control.zoh_feedback');
sim(simulink_model_path)
close_system
close all

%% Simulink Model
% The Simulink model of the interconnection between the models of the physical
% process, the sampling device, and the DAC is shown below. In
% particular, the output of the DAC is connected to the input |u| of the physical
% process by a matrix gain |K|, while the input |v| of the finite state machine
% is equal to the output |y| of the physical process at every sampling instant. 

% Open .slx model. A screenshot of the subsystem will be
% automatically included in the published document.
model_path = 'hybrid.examples.zoh_feedback_control.zoh_feedback';
open_system(which(model_path))

%% Continuous-Time Plant
% The Simulink blocks for the plant subsystem in this example are included below.
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_CPS_ContinuousPlant/f.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_CPS_ContinuousPlant/C.m</include>
% 
% The ADC and ZOH blocks are described in
% <matlab:hybrid.internal.openHelp('CPS_analog_to_digital_converter') Analog-to-Digital Converter> 
% and
% <matlab:hybrid.internal.openHelp('CPS_zero_order_hold') Zero-Order Hold>.

%% Example output
% A solution to the system in this example is plotted below.
hybrid.examples.zoh_feedback_control.postprocess

%% 

% Clean up. It's important to include an empty line before this comment so it's
% not included in the HTML. 

% Close the Simulink file.
close_system 
warning('on','Simulink:Commands:LoadingOlderModel') % Renable warning.

% Change to the doc directory so that the example code is correctly included.
cd(hybrid.getFolderLocation('doc'))


##### SOURCE END #####
-->
 </body>
</html>