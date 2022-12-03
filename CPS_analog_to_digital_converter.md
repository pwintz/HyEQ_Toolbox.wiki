<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    CPS Component: Analog-to-Digital Converter (ADC)
   </h1>
   <!--introduction-->
   <p>
    In this example, an analog-to-digital converter (ADC) is modeled in Simulink as a hybrid system with an input, where the input is sampled periodically by the ADC.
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
     <li>
      <a href="#7">
       ADC Connected to Bouncing Ball
      </a>
     </li>
     <li>
      <a href="#8">
       Simulink Model for ADC Connected to Bouncing Ball
      </a>
     </li>
     <li>
      <a href="#9">
       Example Output
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the package
    <tt>
     hybrid.examples.analog_to_digital_converter
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.analog_to_digital_converter.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.analog_to_digital_converter.adc">
       adc.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.analog_to_digital_converter.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    and in the package
    <tt>
     hybrid.examples.bouncing_ball_with_adc
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.bouncing_ball_with_adc.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.bouncing_ball_with_adc.ball_with_adc">
       ball_with_adc.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.bouncing_ball_with_adc.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of these packages are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+bouncing_ball_with_adc'))">
     <tt>
      Examples\+hybrid\+examples\bouncing_ball_with_adc
     </tt>
    </a>
    and
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+analog_to_digital_converter'))">
     <tt>
      Examples\+hybrid\+examples\analog_to_digital_converter
     </tt>
    </a>
    (clicking these links changes your working directory).
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    The ADC is modeled as a hybrid system with the following data:
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
f(x,u):=\left[\begin{array}{c}
 0 \\
 1
 \end{array}\right],
   &amp; C := \{ (x,u) \in \mathbf{R}^2 \times \mathbf{R} \mid (x_2 \geq 0)
   \wedge (x_2 \leq T_s) \} \\ \\
g(x,u):=\left[ \begin{array}{c}
                   u \\ 0
               \end{array}\right],
   &amp; D: = \{(x,u) \in \mathbf{R}^2 \times \mathbf{R} \mid x_2 &gt; T_s \}
\end{array}$$" src="CPS_analog_to_digital_converter_eq05430726084330322988.png" style="width:417px;height:89px;"/>
   </p>
   <p>
    where
    <img alt="$u$" src="CPS_analog_to_digital_converter_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    is the input to the ADC,
    <img alt="$x_1$" src="CPS_analog_to_digital_converter_eq15101748249292083964.png" style="width:13px;height:9px;"/>
    is a memory state used to store the samples of
    <img alt="$u$" src="CPS_analog_to_digital_converter_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    ,
    <img alt="$x_2$" src="CPS_analog_to_digital_converter_eq06755002702476203006.png" style="width:13px;height:9px;"/>
    is a timer that causes the ADC to sample
    <img alt="$u$" src="CPS_analog_to_digital_converter_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    every
    <img alt="$T_s$" src="CPS_analog_to_digital_converter_eq15904213095574331602.png" style="width:14px;height:13px;"/>
    seconds, and
    <img alt="$T_s &gt; 0$" src="CPS_analog_to_digital_converter_eq15909566044094415110.png" style="width:41px;height:13px;"/>
    denotes the time between samples of
    <img alt="$u$" src="CPS_analog_to_digital_converter_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    .
   </p>
   <h2 id="3">
    Steps to Run Model
   </h2>
   <p>
    The following procedure is used to simulate this example:
   </p>
   <div>
    <ul>
     <li>
      Open
      <a href="matlab:hybrid.examples.analog_to_digital_converter.adc">
       <tt>
        hybrid.examples.analog_to_digital_converter.adc.slx
       </tt>
      </a>
      .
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
    The following diagram shows the Simulink model of the bouncing ball. The contents of the blocks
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
    , etc., are shown below. When the Simulink model is open, the blocks can be viewed and modified by double clicking on them.
   </p>
   <img alt="" hspace="5" src="CPS_analog_to_digital_converter_01.png" vspace="5"/>
   <p>
    The following Matlab embedded functions that describe the sets
    <img alt="$C$" src="CPS_analog_to_digital_converter_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    and
    <img alt="$D$" src="CPS_analog_to_digital_converter_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    and the functions
    <img alt="$f$" src="CPS_analog_to_digital_converter_eq02527148203711597490.png" style="width:8px;height:14px;"/>
    and
    <img alt="$g$" src="CPS_analog_to_digital_converter_eq08202502916237421757.png" style="width:7px;height:10px;"/>
    for the ADC system.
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
    <span class="comment">% Flow map for analog to digial converter.</span>
    msdot = 0*u;       <span class="comment">% measured continuous dynamics</span>
    tau_dot = 1;       <span class="comment">% Timer tau_s</span>
    xdot = [msdot; tau_dot];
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
<span class="keyword">function</span> inC  = C(x, u, sample_time) 
    <span class="comment">% Flow set indicator function for analog to digial converter.</span>
    tau = x(end); <span class="comment">% timer state</span>
    <span class="keyword">if</span> tau &gt;= 0 &amp;&amp; tau &lt;= sample_time
        inC = 1;      <span class="comment">% report flow</span>
    <span class="keyword">elseif</span> tau&gt; sample_time
        inC = 0;      <span class="comment">% do not report flow</span>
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
<span class="keyword">function</span> xplus = g(x, u)
    <span class="comment">% Jump map for for analog to digial converter.</span>
    msplus = u;        <span class="comment">% output = measured input</span>
    tau_plus = 0;     <span class="comment">% Timer tau_s</span>
    xplus = [msplus; tau_plus];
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
<span class="keyword">function</span> inD  = D(x, u, sample_time) 
    <span class="comment">% Jump set indicator function for analog to digial converter.</span>
    tau = x(end); <span class="comment">% timer state</span>
    <span class="keyword">if</span> tau &gt;= 0 &amp;&amp; tau &lt;= sample_time
        inD = 0;          <span class="comment">% do not report jump</span>
    <span class="keyword">elseif</span> tau &gt; sample_time
        inD = 1;          <span class="comment">% report jump</span>
    <span class="keyword">else</span>
        inD = 0;
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <h2 id="6">
    Example Output
   </h2>
   <p>
    Let the input function be
    <img alt="$u(t,j) = \sin(t)$" src="CPS_analog_to_digital_converter_eq07684849001903141311.png" style="width:91px;height:15px;"/>
    and let
    <img alt="$T_s = \pi/8$" src="CPS_analog_to_digital_converter_eq11886585661354428024.png" style="width:57px;height:15px;"/>
    . The solution to the ADC system from
    <img alt="$x(0,0)=[0,0]^\top$" src="CPS_analog_to_digital_converter_eq08646199085733415159.png" style="width:97px;height:17px;"/>
    and with
    <tt>
     T=10
    </tt>
    ,
    <tt>
     J=20, |rule=1
    </tt>
    shows that the ADC samples the sinusoidal input every
    <img alt="$\pi/8$" src="CPS_analog_to_digital_converter_eq06478076383687319069.png" style="width:23px;height:15px;"/>
    seconds.
   </p>
   <img alt="" hspace="5" src="CPS_analog_to_digital_converter_02.png" vspace="5"/>
   <h2 id="7">
    ADC Connected to Bouncing Ball
   </h2>
   <p>
    In this section, the interconnection of a bouncing ball system and an ADC is modeled in Simulink. This shows how an ADC block can be used to discretize a hybrid system.
   </p>
   <p>
    The model of the ADC is the same as above and the model of the bouncing ball subsystem is described in
    [[Modeling a Hybrid System with Embedded Function Blocks (Bouncing Ball with   Input)|Example_1_3]]
    .
   </p>
   <h2 id="8">
    Simulink Model for ADC Connected to Bouncing Ball
   </h2>
   <p>
    The following diagram shows the Simulink model with an ADC subsystem connected to the output of a bouncing ball subsystem. (The ball subsystem is given
    [[here|Example_1_3]]
    .)
   </p>
   <img alt="" hspace="5" src="CPS_analog_to_digital_converter_03.png" vspace="5"/>
   <h2 id="9">
    Example Output
   </h2>
   <p>
    Let the input function to the bouncing ball be
    <img alt="$u(t,j) = 0.2$" src="CPS_analog_to_digital_converter_eq02909268473900075442.png" style="width:76px;height:15px;"/>
    and let
    <img alt="$\gamma = -9.81$" src="CPS_analog_to_digital_converter_eq15529467360398400388.png" style="width:65px;height:14px;"/>
    ,
    <img alt="$\lambda = 0.8$" src="CPS_analog_to_digital_converter_eq04817003970563066561.png" style="width:46px;height:11px;"/>
    , and
    <img alt="$T_s = 0.1$" src="CPS_analog_to_digital_converter_eq12031081436291730691.png" style="width:52px;height:13px;"/>
    . The solution to the interconnection from an initial condition of
    <img alt="$x(0,0)=[0,0]^\top$" src="CPS_analog_to_digital_converter_eq08646199085733415159.png" style="width:97px;height:17px;"/>
    for the bouncing ball and
    <img alt="$x(0,0)=[0,0]^\top$" src="CPS_analog_to_digital_converter_eq08646199085733415159.png" style="width:97px;height:17px;"/>
    for the ADC, and with
    <tt>
     T=10, J=20, rule=1
    </tt>
    , shows that the ADC samples the ball position and velocity every
    <img alt="$0.1$" src="CPS_analog_to_digital_converter_eq06078375368122835400.png" style="width:18px;height:10px;"/>
    seconds.
   </p>
   <img alt="" hspace="5" src="CPS_analog_to_digital_converter_04.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% CPS Component: Analog-to-Digital Converter (ADC)
% In this example, an analog-to-digital converter (ADC) is 
% modeled in Simulink as a hybrid system with an input, where the input
% is sampled periodically by the ADC.
%% 
% The files for this example are found in the package
% |hybrid.examples.analog_to_digital_converter|:
% 
% * <matlab:open('hybrid.examples.analog_to_digital_converter.initialize') initialize.m> 
% * <matlab:hybrid.examples.analog_to_digital_converter.adc adc.slx> 
% * <matlab:open('hybrid.examples.analog_to_digital_converter.postprocess') postprocess.m> 
% 
% and in the package |hybrid.examples.bouncing_ball_with_adc|:
% 
% * <matlab:open('hybrid.examples.bouncing_ball_with_adc.initialize') initialize.m> 
% * <matlab:hybrid.examples.bouncing_ball_with_adc.ball_with_adc ball_with_adc.slx> 
% * <matlab:open('hybrid.examples.bouncing_ball_with_adc.postprocess') postprocess.m> 
% 
% The contents of these packages are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+bouncing_ball_with_adc')) 
%                   |Examples\+hybrid\+examples\bouncing_ball_with_adc|> and
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+analog_to_digital_converter')) 
%                   |Examples\+hybrid\+examples\analog_to_digital_converter|>
% (clicking these links changes your working directory).

%% Mathematical Model
% 
% The ADC is modeled as a hybrid system
% with the following data: 
% 
% $$\begin{array}{ll}
% f(x,u):=\left[\begin{array}{c}
%  0 \\
%  1
%  \end{array}\right],
%    & C := \{ (x,u) \in \mathbf{R}^2 \times \mathbf{R} \mid (x_2 \geq 0)
%    \wedge (x_2 \leq T_s) \} \\ \\
% g(x,u):=\left[ \begin{array}{c} 
%                    u \\ 0
%                \end{array}\right],
%    & D: = \{(x,u) \in \mathbf{R}^2 \times \mathbf{R} \mid x_2 > T_s \}
% \end{array}$$
% 
% where $u$ is the input to the ADC, $x_1$ is a memory state used to store
% the samples of $u$, $x_2$ is a timer that causes the ADC to sample
% $u$ every $T_s$ seconds, and $T_s > 0$ denotes the time between samples of $u$.
%% Steps to Run Model
% 
% The following procedure is used to simulate this example:
% 
% * Open
% <matlab:hybrid.examples.analog_to_digital_converter.adc |hybrid.examples.analog_to_digital_converter.adc.slx|>.   
% * Double-click the block labeled _Double Click to Initialize_.
% * To start the simulation, click the _run_ button or select |Simulation>Run|.
% * Once the simulation finishes, click the block labeled _Double Click to Plot
% Solutions_. Several plots of the computed solution will open.
% 

% Run the initialization script.
hybrid.examples.analog_to_digital_converter.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.analog_to_digital_converter.adc');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, x, and vs output by the simulation into a HybridArc objects.
sol_u = HybridArc(t, 0*t, vs);
sol = HybridArc(t, j, x); %#ok<IJCL> (suppress a warning about 'j')

%% Simulink Model
% The following diagram shows the Simulink model of the bouncing ball. The
% contents of the blocks *flow map* |f|, *flow set* |C|, etc., are shown below. 
% When the Simulink model is open, the blocks can be viewed and modified by
% double clicking on them.

% Open the simulink window to produce screenshot.
open_system(simulink_model_path)

%%
% The following Matlab embedded functions that describe the sets $C$ and $D$
% and the functions $f$ and $g$ for the ADC system.
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_CPS_ADC_1/f.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_CPS_ADC_1/C.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_CPS_ADC_1/g.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_CPS_ADC_1/D.m</include>

%% Example Output
% Let the input function be $u(t,j) = \sin(t)$ and let $T_s = \pi/8$. 
% The solution to the ADC system from $x(0,0)=[0,0]^\top$ and with
% |T=10|, |J=20, |rule=1| shows that the ADC samples the sinusoidal input 
% every $\pi/8$ seconds.

clf
subplot(2,1,1)
pb = HybridPlotBuilder();
hold on
pb.legend('ADC input')...
    .flowColor('green')...
    .jumpColor('none')...
    .plotFlows(sol_u.select(1));
pb.legend('ADC output')...
    .color('blue')...
    .plotFlows(sol.select(1));

subplot(2,1,2)
HybridPlotBuilder()...
.legend('ADC timer')...
.plotFlows(sol.select(2));


%% ADC Connected to Bouncing Ball
% In this section, the interconnection of a bouncing ball system and an
% ADC is modeled in Simulink. This shows how an
% ADC block can be used to discretize a hybrid system.
% 
% The model of the ADC is the same as above and the model of the bouncing ball
% subsystem is described in
% <matlab:hybrid.internal.openHelp('Example_1_3') 
%   Modeling a Hybrid System with Embedded Function Blocks (Bouncing Ball with
%   Input)>.

% Run the initialization script.
hybrid.examples.bouncing_ball_with_adc.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.bouncing_ball_with_adc.ball_with_adc');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, x, and t1, j1, x1 output by the simulation into a HybridArc objects.
sol = HybridArc(t, j, x); %#ok<IJCL> (suppress a warning about 'j)
sol1 = HybridArc(t1, j1, x1);

%% Simulink Model for ADC Connected to Bouncing Ball
% The following diagram shows the Simulink model with an ADC subsystem 
% connected to the output of a bouncing ball subsystem. (The ball subsystem is
% given <matlab:hybrid.internal.openHelp('Example_1_3') here>.)

% Open the simulink window to produce screenshot.
open_system(simulink_model_path)

%% Example Output
% Let the input function to the bouncing ball be $u(t,j) = 0.2$ and let 
% $\gamma = -9.81$, $\lambda = 0.8$, and $T_s = 0.1$. 
% The solution to the interconnection from an initial condition of $x(0,0)=[0,0]^\top$
% for the bouncing ball and $x(0,0)=[0,0]^\top$ for the ADC, and with
% |T=10, J=20, rule=1|, shows that the ADC samples the ball position and 
% velocity every $0.1$ seconds.

clf
pb = HybridPlotBuilder()...
    .subplots('on')...
    .legend('Ball position', 'Ball velocity')...
    .flowColor('black')...
    .jumpColor('green')...
    .plotFlows(sol1.select([1 2]));
hold on
pb.legend('ADC output', 'ADC output')...
    .color('blue')...
    .plotFlows(sol.select([1 2]));

%% 

% Close the Simulink file.
close_system 

% Navigate to the doc/ directory so that code is correctly included with
% "<include>src/...</include>" commands.
cd(hybrid.getFolderLocation('doc')) 


%% 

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