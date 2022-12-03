<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    The Integrator System
   </h1>
   <!--introduction-->
   <p>
    In this page we discuss the internals of the
    <i>
     Integrator System
    </i>
    :
   </p>
   <p>
    <img src="images/Integrator.png" style="width: 100%; max-height: 350px; object-fit: contain"/>
   </p>
   <!--/introduction-->
   <h2>
    Contents
   </h2>
   <div>
    <ul>
     <li>
      <a href="#1">
       Continuous Time (CT) Dynamics
      </a>
     </li>
     <li>
      <a href="#2">
       Jump Logic
      </a>
     </li>
     <li>
      <a href="#3">
       Update Logic
      </a>
     </li>
     <li>
      <a href="#4">
       Stop Logic
      </a>
     </li>
    </ul>
   </div>
   <h2 id="1">
    Continuous Time (CT) Dynamics
   </h2>
   <p>
    The block containing the Continuous Time (CT) Dynamics is shown here:
   </p>
   <p>
    <img alt="" hspace="5" src="images/CTdynamics.png" vspace="5"/>
   </p>
   <p>
    It defines the CT dynamics by assembling the time derivative of the state
    <img alt="$[t\ j\ x^\top]^\top$" src="Help_integrator_system_eq09561448819901802647.png" style="width:54px;height:17px;"/>
    . States
    <img alt="$t$" src="Help_integrator_system_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    and
    <img alt="$j$" src="Help_integrator_system_eq06791872479074567463.png" style="width:6px;height:14px;"/>
    are considered states of the system because they need to be updated throughout the simulation in order to keep track of the time and number of jumps. Without
    <img alt="$t$" src="Help_integrator_system_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    and
    <img alt="$j$" src="Help_integrator_system_eq06791872479074567463.png" style="width:6px;height:14px;"/>
    , solutions could not be plotted accurately. This is given by
   </p>
   <p>
    <img alt="$$
\left[\begin{array}{c}
\dot{t} \\ \dot{j} \\ \dot{x}
\end{array}\right]
=
\left[\begin{array}{c}
1 \\
0 \\
f(x, u)
\end{array}\right].
$$" src="Help_integrator_system_eq08375331557313862410.png" style="width:141px;height:54px;"/>
   </p>
   <p>
    Note that input port
    <img alt="$1$" src="Help_integrator_system_eq02136768035765927026.png" style="width:6px;height:10px;"/>
    takes the value of
    <img alt="$f(x,u)$" src="Help_integrator_system_eq09939162892421854497.png" style="width:42px;height:15px;"/>
    through the output of the
    <i>
     Embedded MATLAB function block f
    </i>
    .
   </p>
   <h2 id="2">
    Jump Logic
   </h2>
   <p>
    The inputs to the jump logic block, shown below, are the output of the blocks
    <i>
     C
    </i>
    and
    <i>
     D
    </i>
    indicating whether the state is in those sets or not, and a random signal with uniform distribution in
    <img alt="$[0,1]$" src="Help_integrator_system_eq11732357906191158172.png" style="width:26px;height:15px;"/>
    .
   </p>
   <p>
    <img src="images/JumpLogic.png" style="width: 100%; max-height: 250px; object-fit: contain"/>
   </p>
   <p>
    The variable
    <i>
     rule
    </i>
    defines whether the simulator gives priority to jumps, priority to flows, or no priority. It is initialized in
    <tt>
     initialize.m
    </tt>
    .
   </p>
   <p>
    The output of the Jump Logic is equal to
    <tt>
     1
    </tt>
    , triggering a jump, when:
   </p>
   <div>
    <ul>
     <li>
      the output of the
      <i>
       D block
      </i>
      is equal to one and
      <tt>
       rule=1
      </tt>
      ,
     </li>
     <li>
      the output of the
      <i>
       C block
      </i>
      is equal to zero,       the output of the
      <i>
       D block
      </i>
      is equal to one, and
      <tt>
       rule=2
      </tt>
      ,
     </li>
     <li>
      the output of the
      <i>
       C block
      </i>
      is equal to zero,       the output of the
      <i>
       D block
      </i>
      is equal to one, and
      <tt>
       rule=3
      </tt>
      ,
     </li>
     <li>
      or the output of the
      <i>
       C block
      </i>
      is equal to one,       the output of the
      <i>
       D block
      </i>
      is equal to one,
      <tt>
       rule = 3
      </tt>
      ,       and the random signal
      <img alt="$r$" src="Help_integrator_system_eq03659017738081218615.png" style="width:6px;height:7px;"/>
      is larger or equal than
      <img alt="$0.5$" src="Help_integrator_system_eq08200310771530261272.png" style="width:18px;height:10px;"/>
      .
     </li>
    </ul>
   </div>
   <p>
    Under these events, the output of this block, which is connected to the integrator external reset input, triggers a reset of the integrator, that is, a jump of
    <img alt="$\mathcal{H}$" src="Help_integrator_system_eq11797507246274464710.png" style="width:12px;height:11px;"/>
    . The reset or jump is activated since the configuration of the reset input is set to "level hold", which executes resets when this external input is equal to one (if the next input remains set to one, multiple resets would be triggered). Otherwise, the output is equal to zero.
   </p>
   <h2 id="3">
    Update Logic
   </h2>
   <p>
    The
    <i>
     Update Logic
    </i>
    block is shown here:
   </p>
   <p>
    <img src="images/UpdateLogic.png" style="width: 100%; max-height: 200px; object-fit: contain"/>
   </p>
   <p>
    The update logic uses the
    <i>
     state port
    </i>
    information of the integrator. This port reports the value of the state of the integrator,
    <img alt="$[t\ j\ x^\top]^\top$" src="Help_integrator_system_eq09561448819901802647.png" style="width:54px;height:17px;"/>
    , at the exact instant that the reset condition becomes true. Notice that
    <img alt="$x^-$" src="Help_integrator_system_eq12338889069952907847.png" style="width:15px;height:9px;"/>
    differs from
    <img alt="$x$" src="Help_integrator_system_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    since at a jump,
    <img alt="$x^-$" src="Help_integrator_system_eq12338889069952907847.png" style="width:15px;height:9px;"/>
    indicates the value of the state that triggers the jump, but it is never assigned as the output of the integrator. In other words,
    <img alt="$x \in D$" src="Help_integrator_system_eq09421097660984235904.png" style="width:38px;height:11px;"/>
    is checked using
    <img alt="$x^-$" src="Help_integrator_system_eq12338889069952907847.png" style="width:15px;height:9px;"/>
    and if true,
    <img alt="$x$" src="Help_integrator_system_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    is reset to
    <img alt="$g(x^-,u)$" src="Help_integrator_system_eq09056570296593157737.png" style="width:50px;height:15px;"/>
    . Notice, however, that
    <img alt="$u$" src="Help_integrator_system_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    is the same because at a jump,
    <img alt="$u$" src="Help_integrator_system_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    indicates the next evaluated value of the input, and it is assigned as the output of the integrator. The flow time
    <img alt="$t$" src="Help_integrator_system_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    is kept constant at jumps and
    <img alt="$j$" src="Help_integrator_system_eq06791872479074567463.png" style="width:6px;height:14px;"/>
    is incremented by one. More precisely,
   </p>
   <p>
    <img alt="$$
\left[\begin{array}{c}
  t^+ \\ j^+ \\ x^+
\end{array}\right]
=
\left[\begin{array}{c}
  t^- \\
  j^{-}+1 \\
  g(x^-,u)
\end{array}\right]
$$" src="Help_integrator_system_eq17461772488131309911.png" style="width:147px;height:54px;"/>
   </p>
   <p>
    where
    <img alt="$[t^-\ j^-\ {x^-}^\top]^\top$" src="Help_integrator_system_eq12703151432937788801.png" style="width:80px;height:18px;"/>
    is the state that triggers the jump.
   </p>
   <h2 id="4">
    Stop Logic
   </h2>
   <p>
    The
    <i>
     Stop Logic
    </i>
    block is shown here:
   </p>
   <p>
    <img src="images/StopLogic.png" style="width: 100%; max-height: 250px; object-fit: contain"/>
   </p>
   <p>
    It stops the simulation under any of the following events:
   </p>
   <div>
    <ul>
     <li>
      The flow time is larger than or equal to the maximum flow time specified by
      <img alt="$T$" src="Help_integrator_system_eq02773292069783016909.png" style="width:11px;height:10px;"/>
      .
     </li>
     <li>
      The jump time is larger than or equal to the maximum number of jumps specified by
      <img alt="$J$" src="Help_integrator_system_eq07719450564690685999.png" style="width:9px;height:11px;"/>
      .
     </li>
     <li>
      The state of the hybrid system
      <img alt="$x$" src="Help_integrator_system_eq16247206711595679522.png" style="width:8px;height:7px;"/>
      is neither in
      <img alt="$C$" src="Help_integrator_system_eq08596374860807106346.png" style="width:11px;height:11px;"/>
      nor in
      <img alt="$D$" src="Help_integrator_system_eq11414838477267473978.png" style="width:12px;height:10px;"/>
      .
     </li>
    </ul>
   </div>
   <p>
    Under any of these events, the output of the logic operator connected to the
    <i>
     Stop block
    </i>
    becomes one, stopping the simulation. Note that the inputs
    <img alt="$C$" src="Help_integrator_system_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    and
    <img alt="$D$" src="Help_integrator_system_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    are routed from the output of the blocks computing whether the state is in
    <img alt="$C$" src="Help_integrator_system_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    or
    <img alt="$D$" src="Help_integrator_system_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    and use the value of
    <img alt="$x^-$" src="Help_integrator_system_eq12338889069952907847.png" style="width:15px;height:9px;"/>
    .
   </p>
  </div>
  <!--
##### SOURCE BEGIN #####
%% The Integrator System
% In this page we discuss the internals of the _Integrator System_: 
% 
% <html> 
% <img src="images/Integrator.png"  style='width: 100%; max-height: 350px; object-fit: contain'> 
% </html>

%% Continuous Time (CT) Dynamics
%
% The block containing the Continuous Time (CT) Dynamics is shown here:
% 
% <<images/CTdynamics.png>>
% 
% It defines the CT dynamics by assembling the 
% time derivative of the state $[t\ j\ x^\top]^\top$. 
% States $t$ and $j$ are considered states of the system because 
% they need to be updated throughout the simulation in order to 
% keep track of the time and number of jumps. Without $t$ and $j$, 
% solutions could not be plotted accurately.
% This is given by
% 
% $$
% \left[\begin{array}{c}
% \dot{t} \\ \dot{j} \\ \dot{x} 
% \end{array}\right]
% = 
% \left[\begin{array}{c}
% 1 \\ 
% 0 \\
% f(x, u)
% \end{array}\right].
% $$
% 
% Note that input port $1$ takes the value of $f(x,u)$ through the output of the
% _Embedded MATLAB function block f_.
%% Jump Logic
% The inputs to the jump logic block, shown below, are the output of the blocks _C_ and _D_
% indicating whether the state is in those sets or not, 
% and a random signal with uniform distribution in $[0,1]$. 
% 
% <html> 
% <img src="images/JumpLogic.png" style='width: 100%; max-height: 250px; object-fit: contain'> 
% </html>
% 
% The variable _rule_ defines whether the simulator gives priority to jumps, 
% priority to flows, or no priority. It is initialized in |initialize.m|.
% 
% The output of the Jump Logic is equal to |1|, triggering a jump, when:
%
% * the output of the _D block_ is equal to one and |rule=1|,
% * the output of the _C block_ is equal to zero, 
%       the output of the _D block_ is equal to one, and |rule=2|,
% * the output of the _C block_ is equal to zero, 
%       the output of the _D block_ is equal to one, and |rule=3|,
% * or the output of the _C block_ is equal to one, 
%       the output of the _D block_ is equal to one, |rule = 3|, 
%       and the random signal $r$ is larger or equal than $0.5$.
% 
% Under these events, the output of this block, which is connected to the integrator external 
% reset input, triggers a reset of the integrator, that is, a jump of $\mathcal{H}$. 
% The reset or jump is activated since the configuration of the reset input is set 
% to "level hold", which executes resets when this external input is equal to one 
% (if the next input remains set to one, multiple resets would be triggered). 
% Otherwise, the output is equal to zero.
% 
%% Update Logic
% 
% The _Update Logic_ block is shown here:
% 
% <html> 
% <img src="images/UpdateLogic.png"  style='width: 100%; max-height: 200px; object-fit: contain'> 
% </html>
% 
% The update logic uses the _state port_ information of the integrator. 
% This port reports the value of the state of the integrator, $[t\ j\ x^\top]^\top$, 
% at the exact instant that the reset condition becomes true. 
% Notice that $x^-$ differs from $x$ since at a jump, 
% $x^-$ indicates the value of the state that triggers the jump, 
% but it is never assigned as the output of the integrator. 
% In other words, $x \in D$ is checked using $x^-$ and if true, 
% $x$ is reset to $g(x^-,u)$. Notice, however, that $u$ is the same because at a jump, 
% $u$ indicates the next evaluated value of the input, 
% and it is assigned as the output of the integrator. 
% The flow time $t$ is kept constant at jumps and $j$ is incremented by one. 
% More precisely,
% 
% $$
% \left[\begin{array}{c}
%   t^+ \\ j^+ \\ x^+ 
% \end{array}\right]
% = 
% \left[\begin{array}{c}
%   t^- \\ 
%   j^{-}+1 \\ 
%   g(x^-,u)
% \end{array}\right]
% $$
% 
% where $[t^-\ j^-\ {x^-}^\top]^\top$ is the state that triggers the jump. 

%% Stop Logic
% 
% The _Stop Logic_ block is shown here:
% 
% <html> 
% <img src="images/StopLogic.png"  style='width: 100%; max-height: 250px; object-fit: contain'> 
% </html>
% 
% It stops the simulation under any of the
% following events:
%
% * The flow time is larger than or equal to the maximum flow time specified by $T$.
% * The jump time is larger than or equal to the maximum number of jumps specified by $J$.
% * The state of the hybrid system $x$ is neither in $C$ nor in $D$.
% 
% Under any of these events, the output of the logic operator
% connected to the _Stop block_ becomes one, stopping the simulation.
% Note that the inputs $C$ and $D$ are routed from the output of the blocks 
% computing whether the state is in $C$ or $D$ and use the value of $x^-$.

##### SOURCE END #####
-->
 </body>
</html>