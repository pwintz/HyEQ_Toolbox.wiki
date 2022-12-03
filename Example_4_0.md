<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Example 4.0:
   </h1>
   <p>
    Following the model of a physical component
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
\dot{x} = f(x,u),
      &amp; C := \{ x \mid x \in \mathbf{R}^{n}\}, \\
x^+ = g(x) = \emptyset, \quad
      &amp; D := \emptyset, \\
y = h(x,u),
\end{array}$$" src="Example_4_0_eq13417556981831475295.png" style="width:244px;height:50px;"/>
   </p>
   <p>
    a linear time-invariant model of the physical component is defined by
   </p>
   <p>
    <img alt="$$
\begin{array}{l}
f(x,u) = f_P(x,u)= A_P x + B_P u, \\ h(x,u) = h(x,u) = M_P x + N_P u
\end{array}
$$" src="Example_4_0_eq10475984638687094414.png" style="width:210px;height:33px;"/>
   </p>
   <p>
    where
    <img alt="$A_P$" src="Example_4_0_eq12318244617372265424.png" style="width:19px;height:13px;"/>
    ,
    <img alt="$B_P$" src="Example_4_0_eq13560950452308858496.png" style="width:19px;height:13px;"/>
    ,
    <img alt="$M_P$" src="Example_4_0_eq06206656459066407439.png" style="width:22px;height:13px;"/>
    , and
    <img alt="$N_P$" src="Example_4_0_eq17749715621942502610.png" style="width:20px;height:13px;"/>
    are matrices of appropriate dimensions. State and input constraints can directly be embedded into the set
    <img alt="$C_P$" src="Example_4_0_eq17756125040114519873.png" style="width:18px;height:13px;"/>
    . For example, the constraint that
    <img alt="$x$" src="Example_4_0_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    has all of its components nonnegative and that
    <img alt="$u$" src="Example_4_0_eq15012583454694319273.png" style="width:8px;height:7px;"/>
    has its components with norm less or equal than one is captured by
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
C_P = \{(x,u)\in\mathbf{R}^{n_P}\times \mathbf{R}^{m_P}\mid x_i \geq 0 \ \forall i \in \{1,2,\ldots,n_P\}\}
\\ \quad\qquad {} \cap \{(x,u)\in\mathbf{R}^{n_P}\times \mathbf{R}^{m_P} \mid |u_i| \leq 1 \  \forall i \in \{1,2,\ldots,m_P\}\}
\end{array}
$$" src="Example_4_0_eq14562928516989809532.png" style="width:386px;height:33px;"/>
   </p>
   <p>
    For example, the evolution of the temperature of a room with a heater can be modeled by a linear-time invariant system with state
    <img alt="$x$" src="Example_4_0_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    denoting the temperature of the room and with input
    <img alt="$u = (u_1,u_2)$" src="Example_4_0_eq08722183470502966528.png" style="width:73px;height:15px;"/>
    , where
    <img alt="$u_1$" src="Example_4_0_eq07970940097796295191.png" style="width:13px;height:9px;"/>
    denotes whether the heater is turned on (
    <img alt="$u_1 = 1$" src="Example_4_0_eq15590179774736908324.png" style="width:40px;height:12px;"/>
    ) or turned off (
    <img alt="$u_1 = 0$" src="Example_4_0_eq04149649351023737969.png" style="width:40px;height:12px;"/>
    ) while
    <img alt="$u_2$" src="Example_4_0_eq00548936361141861308.png" style="width:13px;height:9px;"/>
    denotes the temperature outside the room. The evolution of the temperature is given by
   </p>
   <p>
    <img alt="$$
\begin{array}{l}
 \dot{x} = -x + [z_\Delta \quad 1] \left[\begin{array}{c} u_1 \\
  u_2\end{array}\right] \textrm{ when } (x,u)\in C_P = \{(x,u) \in \mathbf{R} \times\mathbf{R}^2 \mid u_1 \in \{0,1\}\}
\end{array}
$$" src="Example_4_0_eq16656852043846947217.png" style="width:491px;height:36px;"/>
   </p>
   <p>
    where
    <img alt="$z_\Delta$" src="Example_4_0_eq07049062237869023838.png" style="width:15px;height:9px;"/>
    is a constant representing the heater capacity.
   </p>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Example 4.0: 
% Following the model of a physical component 
% 
% $$\begin{array}{ll}
% \dot{x} = f(x,u), 
%       & C := \{ x \mid x \in \mathbf{R}^{n}\}, \\
% x^+ = g(x) = \emptyset, \quad 
%       & D := \emptyset, \\
% y = h(x,u), 
% \end{array}$$
%  
% a linear time-invariant model of the physical component is defined by
% 
% $$
% \begin{array}{l}
% f(x,u) = f_P(x,u)= A_P x + B_P u, \\ h(x,u) = h(x,u) = M_P x + N_P u
% \end{array}
% $$
% 
% where $A_P$, $B_P$, $M_P$, and $N_P$ are matrices of appropriate dimensions. 
% State and input constraints can directly be embedded into the set $C_P$. 
% For example, the constraint that $x$ has all of its components 
% nonnegative and that $u$ has its components with norm
% less or equal than one is captured by 
% 
% $$\begin{array}{ll}
% C_P = \{(x,u)\in\mathbf{R}^{n_P}\times \mathbf{R}^{m_P}\mid x_i \geq 0 \ \forall i \in \{1,2,\ldots,n_P\}\} 
% \\ \quad\qquad {} \cap \{(x,u)\in\mathbf{R}^{n_P}\times \mathbf{R}^{m_P} \mid |u_i| \leq 1 \  \forall i \in \{1,2,\ldots,m_P\}\}
% \end{array}
% $$
% 
% For example, the evolution of the temperature of a room with a heater
% can be modeled by a linear-time invariant system  
% with state $x$ denoting the temperature of the room
% and with input $u = (u_1,u_2)$, where 
% $u_1$ denotes whether the heater is turned on ($u_1 = 1$) or
% turned off ($u_1 = 0$) while $u_2$ denotes the temperature
% outside the room.
% The evolution of the temperature is given by
% 
% $$
% \begin{array}{l}
%  \dot{x} = -x + [z_\Delta \quad 1] \left[\begin{array}{c} u_1 \\ 
%   u_2\end{array}\right] \textrm{ when } (x,u)\in C_P = \{(x,u) \in \mathbf{R} \times\mathbf{R}^2 \mid u_1 \in \{0,1\}\}
% \end{array}
% $$
% 
% where $z_\Delta$ is a constant representing the heater capacity.
##### SOURCE END #####
-->
 </body>
</html>