<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Introduction to Hybrid Systems
   </h1>
   <!--introduction-->
   <p>
    This document gives a brief introduction to the mathematical modeling of hybrid systems and their solutions. A hybrid system
    <img alt="$\mathcal{H}$" src="intro_to_hybrid_systems_eq11797507246274464710.png" style="width:12px;height:11px;"/>
    with state
    <img alt="$x\in \mathbf{R}^n$" src="intro_to_hybrid_systems_eq04058576095568402557.png" style="width:45px;height:11px;"/>
    is modeled as follows:
   </p>
   <p>
    <img alt="$$
\mathcal{H}: \left\{\begin{array}{rl}
    \dot x = f(x) &amp; x \in C
      \\
    x^+ = g(x) &amp;x \in D
\end{array} \right.
$$" src="intro_to_hybrid_systems_eq09577435330543678598.png" style="width:160px;height:36px;"/>
   </p>
   <p>
    Throughout the HyEQ documentation,
    <img alt="$\mathbf{R}$" src="intro_to_hybrid_systems_eq07378229934469313194.png" style="width:13px;height:11px;"/>
    denotes the set of real numbers and
    <img alt="$\mathbf{N} := \{0, 1, \dots\}$" src="intro_to_hybrid_systems_eq09293996609073721670.png" style="width:95px;height:15px;"/>
    denotes the set of natural numbers. We define
    <img alt="$\mathbf{R}_{\geq 0} := [0, \infty).$" src="intro_to_hybrid_systems_eq17278710762133147141.png" style="width:91px;height:15px;"/>
   </p>
   <p>
    The representation of
    <img alt="$\mathcal{H}$" src="intro_to_hybrid_systems_eq11797507246274464710.png" style="width:12px;height:11px;"/>
    , above, indicates that the state
    <img alt="$x$" src="intro_to_hybrid_systems_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    can evolve or
    <i>
     flow
    </i>
    according to the differential equation
    <img alt="$\dot x = f(x)$" src="intro_to_hybrid_systems_eq10050248277798469680.png" style="width:55px;height:15px;"/>
    while
    <img alt="$x \in C,$" src="intro_to_hybrid_systems_eq06435434202541286781.png" style="width:40px;height:14px;"/>
    and can
    <i>
     jump
    </i>
    according to the difference equation
    <img alt="$x^+ = g(x)$" src="intro_to_hybrid_systems_eq06713268434173190806.png" style="width:62px;height:16px;"/>
    while
    <img alt="$x \in D.$" src="intro_to_hybrid_systems_eq08281958447849880471.png" style="width:42px;height:11px;"/>
    The function
    <img alt="$f : C \to \mathbf{R}^n$" src="intro_to_hybrid_systems_eq02843560036940298800.png" style="width:74px;height:14px;"/>
    is called the
    <i>
     flow map
    </i>
    , the set
    <img alt="$C \subset \mathbf{R}^n$" src="intro_to_hybrid_systems_eq02647557596611627359.png" style="width:50px;height:12px;"/>
    is called the
    <i>
     flow set
    </i>
    , the function
    <img alt="$g : D \to \mathbf{R}^n$" src="intro_to_hybrid_systems_eq08131415987127512336.png" style="width:74px;height:14px;"/>
    is called the
    <i>
     jump map
    </i>
    , and the set
    <img alt="$D \subset \mathbf{R}^n$" src="intro_to_hybrid_systems_eq03341949553739513809.png" style="width:50px;height:11px;"/>
    is called the
    <i>
     jump set
    </i>
    .
   </p>
   <p>
    Roughly speaking, a function
    <img alt="$\phi : E \to \mathbf{R}^n$" src="intro_to_hybrid_systems_eq07963887156771993002.png" style="width:74px;height:14px;"/>
    is a
    <i>
     solution
    </i>
    to
    <img alt="$\mathcal{H}$" src="intro_to_hybrid_systems_eq11797507246274464710.png" style="width:12px;height:11px;"/>
    if the following conditions are satisfied:
   </p>
   <div>
    <ol>
     <li>
      <img alt="$\phi(0, 0) \in \overline{C} \cup D.$" src="intro_to_hybrid_systems_eq15485932394671633219.png" style="width:102px;height:17px;"/>
     </li>
     <li>
      The domain
      <img alt="$E \subset \mathbf{R} \times \mathbf{N}$" src="intro_to_hybrid_systems_eq09215763005041310898.png" style="width:74px;height:11px;"/>
      is a
      <i>
       hybrid time domain
      </i>
      where for each
      <img alt="$(t, j) \in E$" src="intro_to_hybrid_systems_eq02498713273453022111.png" style="width:58px;height:15px;"/>
      , the
      <img alt="$t$" src="intro_to_hybrid_systems_eq10146963226942718528.png" style="width:6px;height:10px;"/>
      component is the amount of ordinary time that has elapsed and the
      <img alt="$j$" src="intro_to_hybrid_systems_eq06791872479074567463.png" style="width:6px;height:14px;"/>
      component is the number
      <img alt="$j$" src="intro_to_hybrid_systems_eq06791872479074567463.png" style="width:6px;height:14px;"/>
      of discrete jumps that have occured.
     </li>
     <li>
      For all
      <img alt="$j\in \mathbf{N}$" src="intro_to_hybrid_systems_eq04646499743093467034.png" style="width:38px;height:14px;"/>
      such that
      <img alt="$I^j := \{t \mid (t, j) \in E\}$" src="intro_to_hybrid_systems_eq08819631141074737988.png" style="width:127px;height:17px;"/>
      has nonempty interior, we have that
      <img alt="$\phi(t, j) \in C$" src="intro_to_hybrid_systems_eq08454823245596097797.png" style="width:68px;height:15px;"/>
      for all
      <img alt="$t \in \mathrm{int}\: I^j$" src="intro_to_hybrid_systems_eq03449435553513669128.png" style="width:56px;height:14px;"/>
      and
      <img alt="$\frac{d\phi}{dt} = f(\phi(t, j))$" src="intro_to_hybrid_systems_eq13330538341054274604.png" style="width:91px;height:19px;"/>
      for almost all
      <img alt="$t \in I^j$" src="intro_to_hybrid_systems_eq05198327460036822949.png" style="width:35px;height:14px;"/>
      . We call
      <img alt="$I^j$" src="intro_to_hybrid_systems_eq07250942367965156394.png" style="width:12px;height:13px;"/>
      an
      <i>
       interval of flow
      </i>
      .
     </li>
     <li>
      At each
      <img alt="$(t, j) \in E$" src="intro_to_hybrid_systems_eq02498713273453022111.png" style="width:58px;height:15px;"/>
      such that
      <img alt="$(t, j+1) \in E$" src="intro_to_hybrid_systems_eq17656656478283262427.png" style="width:84px;height:15px;"/>
      , then
      <img alt="$\phi(t, j) \in D$" src="intro_to_hybrid_systems_eq02291495132966073459.png" style="width:69px;height:15px;"/>
      and
      <img alt="$\phi(t, j+1) = g(\phi(t, j))$" src="intro_to_hybrid_systems_eq04679771959389136496.png" style="width:140px;height:15px;"/>
      . We call such a
      <img alt="$(t, j)$" src="intro_to_hybrid_systems_eq02322525278786182439.png" style="width:28px;height:15px;"/>
      a
      <i>
       jump time
      </i>
      .
     </li>
    </ol>
   </div>
   <p>
    For a rigorous definition of hybrid solutions, see Chapter 2 of
    <i>
     Hybrid Dynamical Systems
    </i>
    by Goebel, Sanfelice, and Teel [1]. See also
    <i>
     Hybrid Feedback Control
    </i>
    by Sanfelice [2].
   </p>
   <!--/introduction-->
   <p>
    <h2>
     References
    </h2>
   </p>
   <p>
    [1] R. Goebel, R. G. Sanfelice, and A. R. Teel,
    <i>
     Hybrid dynamical systems: modeling, stability, and robustness
    </i>
    . Princeton University Press, 2012.
   </p>
   <p>
    [2] R. G. Sanfelice,
    <i>
     Hybrid Feedback Control
    </i>
    . Princeton University Press, 2021.
   </p>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Introduction to Hybrid Systems
% This document gives a brief introduction to the mathematical modeling of
% hybrid systems and their solutions.
% A hybrid system $\mathcal{H}$ with state $x\in \mathbf{R}^n$ 
% is modeled as follows:
% 
% $$ 
% \mathcal{H}: \left\{\begin{array}{rl}
%     \dot x = f(x) & x \in C  
%       \\
%     x^+ = g(x) &x \in D
% \end{array} \right.
% $$ 
% 
% Throughout the HyEQ documentation, $\mathbf{R}$ denotes the set of real numbers
% and $\mathbf{N} := \{0, 1, \dots\}$ denotes the set of natural numbers. We
% define $\mathbf{R}_{\geq 0} := [0, \infty).$
% 
% The representation of $\mathcal{H}$, above, indicates that the state $x$ can evolve or
% _flow_ according to the differential equation $\dot x = f(x)$ while $x \in C,$
% and can _jump_ according to the difference equation $x^+ = g(x)$ while $x \in D.$
% The function $f : C \to \mathbf{R}^n$ is called the _flow map_, the
% set $C \subset \mathbf{R}^n$ is called the _flow set_, the function $g :
% D \to \mathbf{R}^n$ is called the _jump map_, and the set $D
% \subset \mathbf{R}^n$ is called the _jump set_.
% 
% Roughly speaking, a function $\phi : E \to \mathbf{R}^n$ is a _solution_ 
% to $\mathcal{H}$ if the following conditions are satisfied:
%  
% # $\phi(0, 0) \in \overline{C} \cup D.$
% # The domain $E \subset \mathbf{R} \times \mathbf{N}$ is a 
% _hybrid time domain_ where for each $(t, j) \in E$, the $t$ 
% component is the amount of ordinary time that has elapsed and the $j$ component
% is the number $j$ of discrete jumps that have occured.
% # For all $j\in \mathbf{N}$ such that $I^j := \{t \mid (t, j) \in E\}$ has
% nonempty interior, we have that $\phi(t, j) \in C$ for all 
% $t \in \mathrm{int}\: I^j$ and 
% $\frac{d\phi}{dt} = f(\phi(t, j))$ for almost all $t
% \in I^j$. We call $I^j$ an _interval of flow_.
% # At each $(t, j) \in E$ such that $(t, j+1) \in E$, then
% $\phi(t, j) \in D$ and $\phi(t, j+1) = g(\phi(t, j))$. We call such a $(t, j)$
% a _jump time_.
% 
% For a rigorous definition of hybrid solutions, see Chapter 2 of _Hybrid
% Dynamical Systems_ by Goebel, Sanfelice, and Teel [1]. See also _Hybrid
% Feedback Control_ by Sanfelice [2].

%% 
% <html><h2>References</h2></html>
% 
% [1] R. Goebel, R. G. Sanfelice, and A. R. Teel, _Hybrid dynamical systems:
% modeling, stability, and robustness_. Princeton University Press, 2012.  
% 
% [2] R. G. Sanfelice, _Hybrid Feedback Control_. Princeton University Press, 2021.

##### SOURCE END #####
-->
 </body>
</html>