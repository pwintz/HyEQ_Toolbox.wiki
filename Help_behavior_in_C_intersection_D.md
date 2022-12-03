<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Behavior in the Intersection of C and D
   </h1>
   <!--introduction-->
   <p>
    This example demonstrates how to define the behavior of simulations in the intersection of the flow and jump sets.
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
       Priority Rules for Intersection of C and D
      </a>
     </li>
     <li>
      <a href="#4">
       Jump Priority (
       <tt>
        rule = 1
       </tt>
       )
      </a>
     </li>
     <li>
      <a href="#5">
       Flow Priority (
       <tt>
        rule = 2
       </tt>
       )
      </a>
     </li>
     <li>
      <a href="#7">
       Random Priority (
       <tt>
        rule = 3
       </tt>
       )
      </a>
     </li>
     <li>
      <a href="#8">
       Numerical Limitations
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the
    [[package|MATLAB_packages]]
    <tt>
     hybrid.examples.behavior_in_C_intersection_D
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.behavior_in_C_intersection_D.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.behavior_in_C_intersection_D.hybrid_priority">
       hybrid_priority.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.behavior_in_C_intersection_D.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+behavior_in_C_intersection_D'))">
     <tt>
      Examples\+hybrid\+examples\behavior_in_C_intersection_D
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    Consider the hybrid system with data
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
f(x) := x &amp; C:= [1, 3] \cup [5, 9] \\ \\
g(x) := \left\{\begin{array}{ll}
                      \mathrm{round}(x+1) &amp; \textrm{if } x \leq 6 \\
                      0 &amp; \textrm{if } x = 7
\end{array}\right. &amp; D:= \{0\}\cup [2, 6] \cup \{7\}.
\end{array}$$" src="Help_behavior_in_C_intersection_D_eq06002662915138639013.png" style="width:384px;height:70px;"/>
   </p>
   <p>
    The sets
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    and
    <img alt="$D$" src="Help_behavior_in_C_intersection_D_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    are visualized here:
   </p>
   <p>
    <img alt="$$\begin{array}{cccccccccccc}
C: &amp;   &amp; [ &amp;   &amp; ] &amp;   &amp; [ &amp;   &amp;   &amp;   &amp; ] \\
D: &amp; * &amp;   &amp; [ &amp;   &amp;   &amp;   &amp; ] &amp; * &amp;   &amp; \\
\hline
x: &amp;     0 &amp; 1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6 &amp; 7 &amp; 8 &amp; 9
\end{array}$$" src="Help_behavior_in_C_intersection_D_eq15410722609193729168.png" style="width:256px;height:48px;"/>
   </p>
   <p>
    Solutions to this model are not unique because solutions are allowed to both flow or jump everywhere in
    <img alt="$[2, 3) \cup [5, 6] \cup \{7\}.$" src="Help_behavior_in_C_intersection_D_eq08781927684926344531.png" style="width:117px;height:15px;"/>
    (Note that despite
    <img alt="$3$" src="Help_behavior_in_C_intersection_D_eq14814361333581038663.png" style="width:6px;height:10px;"/>
    being in
    <img alt="$C\cap D$" src="Help_behavior_in_C_intersection_D_eq16538887852791676559.png" style="width:39px;height:11px;"/>
    , it is not possible to flow because the trajectory would immediately leave
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    .)
   </p>
   <h2 id="3">
    Priority Rules for Intersection of C and D
   </h2>
   <p>
    When solving hybrid systems, the HyEQ Toolbox only computes a single solution, so we must specify which of the various possible solutions are computed. This is done is by defining a variable
    <tt>
     rule
    </tt>
    in the MATLAB workspace. The value of
    <tt>
     rule
    </tt>
    specifies whether flows or jumps have priority in
    <img alt="$C \cap D$" src="Help_behavior_in_C_intersection_D_eq11999994980825877005.png" style="width:39px;height:11px;"/>
    .
   </p>
   <div>
    <ul>
     <li>
      If
      <tt>
       rule = 1
      </tt>
      , jumps have priority.
     </li>
     <li>
      If
      <tt>
       rule = 2
      </tt>
      , flows have priority.
     </li>
     <li>
      If
      <tt>
       rule = 3
      </tt>
      , then flowing and jumping is randomly selected at each time step.
     </li>
    </ul>
   </div>
   <p>
    The following simulations show the use of the variable
    <tt>
     rule
    </tt>
    priority of flowing vs jumping when computing solutions inside
    <img alt="$C\cap D$" src="Help_behavior_in_C_intersection_D_eq16538887852791676559.png" style="width:39px;height:11px;"/>
    .
   </p>
   <h2 id="4">
    Jump Priority (
    <tt>
     rule = 1
    </tt>
    )
   </h2>
   <p>
    When
    <tt>
     rule=1
    </tt>
    , jumps have priorty, so anytime a (numerical) solution
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    is in
    <img alt="$C\cap D$" src="Help_behavior_in_C_intersection_D_eq16538887852791676559.png" style="width:39px;height:11px;"/>
    , then
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    will jump. For the model presented above, this effectively restricts
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    as shown here:
   </p>
   <p>
    <img alt="$$\begin{array}{rccccccccccc}
C \textrm{ (effective)}: &amp;   &amp; [ &amp; ) &amp;   &amp;   &amp;   &amp; ( &amp;\circ&amp;   &amp; ] \\
D:                       &amp; * &amp;   &amp; [ &amp;   &amp;   &amp;   &amp; ] &amp;  *  &amp;   &amp;   \\
\hline
x:                       &amp; 0 &amp; 1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6 &amp;  7  &amp; 8 &amp; 9
\end{array}$$" src="Help_behavior_in_C_intersection_D_eq17032146213066235081.png" style="width:322px;height:48px;"/>
   </p>
   <p>
    The following plot shows a solution from
    <img alt="$x0=0$" src="Help_behavior_in_C_intersection_D_eq07769616692644308667.png" style="width:42px;height:10px;"/>
    with jump priority (
    <tt>
     rule=1
    </tt>
    ). The solution always jumps except when
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    is in
    <img alt="$[1, 2) \subset C \setminus D$" src="Help_behavior_in_C_intersection_D_eq11746391226201668427.png" style="width:86px;height:15px;"/>
    .
   </p>
   <img alt="" hspace="5" src="Help_behavior_in_C_intersection_D_01.png" vspace="5"/>
   <img alt="" hspace="5" src="Help_behavior_in_C_intersection_D_02.png" vspace="5"/>
   <h2 id="5">
    Flow Priority (
    <tt>
     rule = 2
    </tt>
    )
   </h2>
   <p>
    When
    <tt>
     rule=2
    </tt>
    , flows have priorty, so anytime a solution
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    is in
    <img alt="$C\cap D$" src="Help_behavior_in_C_intersection_D_eq16538887852791676559.png" style="width:39px;height:11px;"/>
    , then
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    will flow unless
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    is on the boundary of
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    and
    <img alt="$f(x)$" src="Help_behavior_in_C_intersection_D_eq01058714691934937683.png" style="width:26px;height:15px;"/>
    points out of
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    . For the model presented above, this effectively restricts
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    as shown here:
   </p>
   <p>
    <img alt="$$\begin{array}{rccccccccccc}
C:                       &amp;   &amp; [ &amp;   &amp; ] &amp;   &amp; [ &amp;   &amp;   &amp;   &amp; ] \\
D \textrm{ (effective)}: &amp; * &amp;   &amp;   &amp; ( &amp;   &amp; ) &amp;   &amp;   &amp;   &amp;   \\
\hline
x:                       &amp; 0 &amp; 1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6 &amp; 7 &amp; 8 &amp; 9
\end{array}$$" src="Help_behavior_in_C_intersection_D_eq13199756020826216328.png" style="width:324px;height:48px;"/>
   </p>
   <p>
    The following plot shows a solution from
    <img alt="$x0=0$" src="Help_behavior_in_C_intersection_D_eq07769616692644308667.png" style="width:42px;height:10px;"/>
    with flow priority (
    <tt>
     rule=2
    </tt>
    ). The solution only jumps when
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    is in
    <img alt="$\{0\} \cup (3, 4) = D \setminus C$" src="Help_behavior_in_C_intersection_D_eq07519036005105479914.png" style="width:128px;height:15px;"/>
    . At the end of the solution,
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    leaves
    <img alt="$C \cup D$" src="Help_behavior_in_C_intersection_D_eq15006533060250892825.png" style="width:39px;height:11px;"/>
    and terminates.
   </p>
   <img alt="" hspace="5" src="Help_behavior_in_C_intersection_D_03.png" vspace="5"/>
   <img alt="" hspace="5" src="Help_behavior_in_C_intersection_D_04.png" vspace="5"/>
   <p>
    Note that the stopping logic is implemented such that when the state of the hybrid system is not in
    <img alt="$(C \cup D)$" src="Help_behavior_in_C_intersection_D_eq01697855442030239937.png" style="width:50px;height:15px;"/>
    , then the simulation is stopped. In particular, if this condition becomes true while flowing, then the last value of the computed solution will not belong to
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    .
   </p>
   <h2 id="7">
    Random Priority (
    <tt>
     rule = 3
    </tt>
    )
   </h2>
   <p>
    When
    <tt>
     rule=3
    </tt>
    , then at each time step that a solution
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    is in
    <img alt="$C \cap D,$" src="Help_behavior_in_C_intersection_D_eq07784401982879093027.png" style="width:43px;height:14px;"/>
    there is 50% chance of jumping and 50% chance of flowing.
   </p>
   <p>
    For the model presented above, the intersection of
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    and
    <img alt="$D$" src="Help_behavior_in_C_intersection_D_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    is illustrated here. Within the intersection, either flowing or jumping can occur in numerical solutions.
   </p>
   <p>
    <img alt="$$\begin{array}{cccccccccccc}
C \cap D: &amp;   &amp;   &amp; [ &amp; ] &amp;   &amp; [ &amp; ] &amp; * &amp;   &amp; \\
\hline
x:        &amp; 0 &amp; 1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6 &amp; 7 &amp; 8 &amp; 9
\end{array}$$" src="Help_behavior_in_C_intersection_D_eq07426543734686077277.png" style="width:283px;height:30px;"/>
   </p>
   <p>
    A solution computed with
    <tt>
     rule=3
    </tt>
    is shown below. The first interval of flow ends around
    <img alt="$t=0.7$" src="Help_behavior_in_C_intersection_D_eq15806882266572697529.png" style="width:43px;height:10px;"/>
    , shortly after the solution enters
    <img alt="$[2,3]$" src="Help_behavior_in_C_intersection_D_eq02883538184916099091.png" style="width:26px;height:15px;"/>
    . Because there is a 50-50 chance of jumping at each time step, jumps tend to happen very quickly when a solution enters an interval in
    <img alt="$C \cap D$" src="Help_behavior_in_C_intersection_D_eq11999994980825877005.png" style="width:39px;height:11px;"/>
    . The solution then jumps several times in
    <img alt="$D \setminus C$" src="Help_behavior_in_C_intersection_D_eq02759591869127749973.png" style="width:38px;height:15px;"/>
    until
    <img alt="$x = 7 \in C\cap D$" src="Help_behavior_in_C_intersection_D_eq10254499558858560882.png" style="width:93px;height:12px;"/>
    . The first time this happens, the solution happens to jump, reseting
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    to
    <img alt="$0$" src="Help_behavior_in_C_intersection_D_eq11318174275339748612.png" style="width:6px;height:10px;"/>
    , but the second time it happens to flow, causing it to leave
    <img alt="$D$" src="Help_behavior_in_C_intersection_D_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    and eventually leave
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    as well.
   </p>
   <img alt="" hspace="5" src="Help_behavior_in_C_intersection_D_05.png" vspace="5"/>
   <img alt="" hspace="5" src="Help_behavior_in_C_intersection_D_06.png" vspace="5"/>
   <h2 id="8">
    Numerical Limitations
   </h2>
   <p>
    Isolated points in
    <img alt="$D$" src="Help_behavior_in_C_intersection_D_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    that are also in
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    , such as
    <img alt="$x=7$" src="Help_behavior_in_C_intersection_D_eq01626710642674360934.png" style="width:35px;height:10px;"/>
    , require extra care. If a solution starts at
    <tt>
     x0=6.1
    </tt>
    , then it will almost certainly flow pass
    <img alt="$7 \in D$" src="Help_behavior_in_C_intersection_D_eq10481708660305233460.png" style="width:37px;height:11px;"/>
    without jumping (even if
    <tt>
     rule=1
    </tt>
    ) because the odds of the numerical value of
    <tt>
     x
    </tt>
    ever being exactly
    <img alt="$7$" src="Help_behavior_in_C_intersection_D_eq08035956132101697237.png" style="width:6px;height:10px;"/>
    is minuscule. Thus, from a numerical standpoint,
    <tt>
     x
    </tt>
    never enters
    <img alt="$D$" src="Help_behavior_in_C_intersection_D_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    . Isolated points in
    <img alt="$D$" src="Help_behavior_in_C_intersection_D_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    on the boundary of
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    require similar care, as the solution is likely to terminate rather than enter the jump set.
   </p>
   <img alt="" hspace="5" src="Help_behavior_in_C_intersection_D_07.png" vspace="5"/>
   <img alt="" hspace="5" src="Help_behavior_in_C_intersection_D_08.png" vspace="5"/>
   <p>
    Furthermore, suppose the jump map given above is modified by removing the
    <img alt="$\mathrm{round}$" src="Help_behavior_in_C_intersection_D_eq03644233851645307160.png" style="width:38px;height:11px;"/>
    function, as shown here
   </p>
   <p>
    <img alt="$$
g(x) := \left\{\begin{array}{ll}
                      x+1 &amp; \textrm{if } x \leq 6 \\
                      0 &amp; \textrm{if } x = 7.
\end{array}\right. $$" src="Help_behavior_in_C_intersection_D_eq10294230373315954706.png" style="width:170px;height:36px;"/>
   </p>
   <p>
    For a solution from
    <tt>
     x0=1
    </tt>
    with jump priority
    <tt>
     rule=1
    </tt>
    , one might expect that a solution will flow until
    <img alt="$x = 2\in D,$" src="Help_behavior_in_C_intersection_D_eq01185706004167448790.png" style="width:69px;height:14px;"/>
    jump several times until
    <img alt="$x=7\in D$" src="Help_behavior_in_C_intersection_D_eq14268566496977198922.png" style="width:65px;height:11px;"/>
    and reset to
    <img alt="$x=0$" src="Help_behavior_in_C_intersection_D_eq04399950071080211931.png" style="width:34px;height:10px;"/>
    . This will not happen, however, because the numerical solver cannot determine the exact position of
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    when it enters
    <img alt="$D$" src="Help_behavior_in_C_intersection_D_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    at
    <img alt="$x=2$" src="Help_behavior_in_C_intersection_D_eq04851200360885152548.png" style="width:34px;height:10px;"/>
    , so the solution flows slightly past
    <img alt="$2$" src="Help_behavior_in_C_intersection_D_eq10041624201793903543.png" style="width:6px;height:10px;"/>
    , say, to
    <img alt="$2.0001$" src="Help_behavior_in_C_intersection_D_eq11489283807112846725.png" style="width:40px;height:10px;"/>
    . Then, after several jumps,
    <img alt="$x$" src="Help_behavior_in_C_intersection_D_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    is at
    <img alt="$7.0001 \not\in D$" src="Help_behavior_in_C_intersection_D_eq13898796546279885493.png" style="width:70px;height:14px;"/>
    , at which point it flows until it leaves
    <img alt="$C.$" src="Help_behavior_in_C_intersection_D_eq14828248205916744341.png" style="width:14px;height:11px;"/>
    Therefore, one must be careful in the design of
    <img alt="$C$" src="Help_behavior_in_C_intersection_D_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    and
    <img alt="$D$" src="Help_behavior_in_C_intersection_D_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    to ensure that numerical calculations do not create undesired behavior.
   </p>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Behavior in the Intersection of C and D
% This example demonstrates how to define the behavior of simulations in the
% intersection of the flow and jump sets.

%% 
% The files for this example are found in the <matlab:hybrid.internal.openHelp('MATLAB_packages') package>
% |hybrid.examples.behavior_in_C_intersection_D|:
% 
% * <matlab:open('hybrid.examples.behavior_in_C_intersection_D.initialize') initialize.m> 
% * <matlab:hybrid.examples.behavior_in_C_intersection_D.hybrid_priority hybrid_priority.slx> 
% * <matlab:open('hybrid.examples.behavior_in_C_intersection_D.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+behavior_in_C_intersection_D')) |Examples\+hybrid\+examples\behavior_in_C_intersection_D|>
% (clicking this link changes your working directory). 

%% Mathematical Model
% Consider the hybrid system with data
% 
% $$\begin{array}{ll}
% f(x) := x & C:= [1, 3] \cup [5, 9] \\ \\
% g(x) := \left\{\begin{array}{ll} 
%                       \mathrm{round}(x+1) & \textrm{if } x \leq 6 \\ 
%                       0 & \textrm{if } x = 7
% \end{array}\right. & D:= \{0\}\cup [2, 6] \cup \{7\}.
% \end{array}$$
% 
% The sets $C$ and $D$ are visualized here:
%
% $$\begin{array}{cccccccccccc}
% C: &   & [ &   & ] &   & [ &   &   &   & ] \\
% D: & * &   & [ &   &   &   & ] & * &   & \\
% \hline
% x: &     0 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9
% \end{array}$$
% 
% Solutions to this model are not unique because solutions are allowed to
% both flow or jump everywhere in $[2, 3) \cup [5, 6] \cup \{7\}.$ (Note that
% despite $3$ being in $C\cap D$, it is not possible to flow because the
% trajectory would immediately leave $C$.) 

%% Priority Rules for Intersection of C and D
% When solving hybrid systems, the HyEQ Toolbox only computes a single solution,
% so we must specify which of the various possible solutions are computed. 
% This is done is by defining a variable |rule| in the MATLAB workspace. The
% value of |rule| specifies whether flows or jumps have priority in $C \cap D$. 
% 
% * If |rule = 1|, jumps have priority.
% * If |rule = 2|, flows have priority.
% * If |rule = 3|, then flowing and jumping is randomly selected at each time step.
% 
% The following simulations show the use of the variable |rule| priority of
% flowing vs jumping when computing solutions inside $C\cap D$. 

%% Jump Priority (|rule = 1|) 
% When |rule=1|, jumps have priorty, so anytime a (numerical) solution $x$ is in $C\cap D$,
% then $x$ will jump. For the model presented above, this effectively restricts
% $C$ as shown here:
% 
% $$\begin{array}{rccccccccccc}
% C \textrm{ (effective)}: &   & [ & ) &   &   &   & ( &\circ&   & ] \\
% D:                       & * &   & [ &   &   &   & ] &  *  &   &   \\
% \hline
% x:                       & 0 & 1 & 2 & 3 & 4 & 5 & 6 &  7  & 8 & 9
% \end{array}$$
%  
% The following plot shows a solution from $x0=0$ with jump priority (|rule=1|).
% The solution always jumps except when 
% $x$ is in $[1, 2) \subset C \setminus D$.

% Run the initialization script.
hybrid.examples.behavior_in_C_intersection_D.initialize
rule = 1; %#ok<NASGU> Used in Simulink model.

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.behavior_in_C_intersection_D.hybrid_priority');
sim(simulink_model_path)
close_system

%% Flow Priority (|rule = 2|) 
% When |rule=2|, flows have priorty, so anytime a solution $x$ is in $C\cap D$,
% then $x$ will flow unless $x$ is on the boundary of $C$ and $f(x)$ points out
% of $C$. For the model presented above, this effectively restricts
% $C$ as shown here:
% 
% $$\begin{array}{rccccccccccc}
% C:                       &   & [ &   & ] &   & [ &   &   &   & ] \\
% D \textrm{ (effective)}: & * &   &   & ( &   & ) &   &   &   &   \\
% \hline
% x:                       & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9
% \end{array}$$
%  
% The following plot shows a solution from $x0=0$ with flow priority (|rule=2|).
% The solution only jumps when $x$ is in $\{0\} \cup (3, 4) = D \setminus C$.
% At the end of the solution, $x$ leaves $C \cup D$ and terminates. 

% Run the initialization script.
hybrid.examples.behavior_in_C_intersection_D.initialize

x0 = 0; %#ok<NASGU> Variable is used within the Simulink model.
rule = 2; %#ok<NASGU> Variable is used within the Simulink model.

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.behavior_in_C_intersection_D.hybrid_priority');
sim(simulink_model_path)
close_system

%%
% Note that the stopping logic is implemented such that when the
% state of the hybrid system is not in $(C \cup D)$, then the
% simulation is stopped. In particular, if this condition becomes true
% while flowing, then the last value of the computed solution will not
% belong to $C$.

%% Random Priority (|rule = 3|)
% When |rule=3|, then at each time step that a solution $x$ is in $C \cap D,$
% there is 50% chance of jumping and 50% chance of flowing.
% 
% For the model presented above, the intersection of $C$ and $D$ is illustrated
% here. Within the intersection, either flowing or jumping can occur in
% numerical solutions.
% 
% $$\begin{array}{cccccccccccc}
% C \cap D: &   &   & [ & ] &   & [ & ] & * &   & \\
% \hline
% x:        & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9
% \end{array}$$
% 
% A solution computed with |rule=3| is shown below. The first
% interval of flow ends around $t=0.7$, shortly after the solution enters
% $[2,3]$. Because there is a 50-50 chance of jumping at each time step, jumps
% tend to happen very quickly when a solution enters an interval in $C \cap D$.
% The solution then jumps several times in $D \setminus C$ until 
% $x = 7 \in C\cap D$. The first time this happens, the solution happens to
% jump, reseting $x$ to $0$, but the second time it happens to flow, causing it
% to leave $D$ and eventually leave $C$ as well. 

% 
% This simulation also reveals that this implementation does not
% precisely generate hybrid arcs. The maximum step size was set to |0.1
% e-3|. The solution flows during the first two steps of the integration
% of the flows with maximum step size. The value at |t=0.1e-3| is very
% close to |1|. At |t=0.2e-3|, instead of assuming a value given by the
% flow map, the value of the solution is about |0.5|, which is the
% result of the jump occurring at |(0.2e-3,0)|. This is the value stored
% in $x$ at such time by the integrator. Note that the value of |x| at
% |(0.2e-3,0)| is the one given by the flow map that triggers the jump,
% and if available for recording, it should be stored in |(0.2e-3,0)|.
% This is a limitation of the current implementation.
 
% Run the initialization script.
hybrid.examples.behavior_in_C_intersection_D.initialize
x0 = 0; %#ok<NASGU> Variable is used within the Simulink model.
rule = 3;

% Set the seed for the random number generator so that we consistently 
% generate an interesting plot.
rng(12)

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.behavior_in_C_intersection_D.hybrid_priority');
sim(simulink_model_path)
close_system

%% Numerical Limitations
% Isolated points in $D$ that are also in $C$, such as $x=7$, require
% extra care. If a solution starts at |x0=6.1|, then it will almost
% certainly flow pass $7 \in D$ without jumping (even if |rule=1|)
% because the odds of the numerical value of |x| ever being exactly $7$ is
% minuscule. Thus, from a numerical standpoint, |x| never enters $D$. 
% Isolated points in $D$ on theÂ boundaryÂ of $C$ require similar care, 
% as the solution is likely to terminate rather than enter the jump set.

% Run the initialization script.
hybrid.examples.behavior_in_C_intersection_D.initialize

x0 = 6.2; % Must be strictly between 6 and 7.

% Run the Simulink model.
simulink_model_path = which('hybrid.examples.behavior_in_C_intersection_D.hybrid_priority');
sim(simulink_model_path)
close_system

%%
% Furthermore, suppose the jump map given above is modified by removing the
% $\mathrm{round}$ function, as shown here
% 
% $$
% g(x) := \left\{\begin{array}{ll} 
%                       x+1 & \textrm{if } x \leq 6 \\ 
%                       0 & \textrm{if } x = 7.
% \end{array}\right. $$
% 
% For a solution from |x0=1| with jump priority |rule=1|, one might expect that
% a solution will flow until $x = 2\in D,$ jump several times until $x=7\in D$
% and reset to $x=0$. This will not happen, however, because the numerical
% solver cannot determine the exact position of $x$ when it enters $D$ at $x=2$,
% so the solution flows slightly past $2$, say, to $2.0001$. Then, after several
% jumps, $x$ is at $7.0001 \not\in D$, at which point it flows until it leaves
% $C.$ Therefore, one must be careful in the design of $C$ and $D$ to ensure
% that numerical calculations do not create undesired behavior.

%% 

% Clean up. It's important to include an empty line before this comment so it's
% not included in the HTML. 

% Close the Simulink file.
close_system('', 0)
warning('on','Simulink:Commands:LoadingOlderModel') % Renable warning.

% Navigate to the doc/ directory so that code is correctly included with
% "<include>src/...</include>" commands.
cd(hybrid.getFolderLocation('doc')) 

##### SOURCE END #####
-->
 </body>
</html>