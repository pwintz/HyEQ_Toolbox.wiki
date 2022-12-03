<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Example 2: Synchronization of Two Fireflies
   </h1>
   <!--introduction-->
   <p>
    In this example, two hybrid subsystems in Simulink are used to model a pair of fireflies that exhibit synchronization of their flashes.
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
     hybrid.examples.fireflies
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.fireflies.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.fireflies.fireflies">
       fireflies.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.fireflies.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+fireflies'))">
     <tt>
      Examples\+hybrid\+examples\fireflies
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <p>
    Consider a biological example of the synchronization of two fireflies flashing. The fireflies can be modeled mathematically as periodic oscillators which tend to synchronize their flashing until they are flashing in phase with each other. A state value of
    <img alt="$\tau_i=1$" src="Example_fireflies_eq04792831964923307522.png" style="width:37px;height:13px;"/>
    corresponds to a flash, and after each flash, the firefly automatically resets its internal timer (periodic cycle) to
    <img alt="$\tau_i=0$" src="Example_fireflies_eq14468922798914499719.png" style="width:38px;height:13px;"/>
    . The synchronization of the fireflies can be modeled as an interconnection of two hybrid systems because every time one firefly flashes, the other firefly notices and jumps ahead in its internal timer
    <img alt="$\tau$" src="Example_fireflies_eq00761495372935892241.png" style="width:8px;height:7px;"/>
    by
    <img alt="$(1+\varepsilon)\tau$" src="Example_fireflies_eq05339341433142323602.png" style="width:50px;height:15px;"/>
    , where
    <img alt="$\varepsilon$" src="Example_fireflies_eq13794615980392037191.png" style="width:6px;height:7px;"/>
    is a biologically determined coefficient. This happens until eventually both fireflies synchronize their internal timers and are flashing simultaneously.
   </p>
   <h2 id="3">
    Mathematical Model
   </h2>
   <p>
    Each firefly can be modeled as a hybrid system given by
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
f_i(\tau_i,u_i) := 1,
&amp; C_i := \{(\tau_i,u_i)\in \mathbf{R}^{2}\mid 0 \leq \tau_i \leq 1\}\cap
\{(\tau_i,u_i)\in \mathbf{R}^{2}\mid 0 \leq u_i \leq 1\} \\
g_i(\tau_i,u_i) :=
\left\{
\begin{array}{ll}
(1+ \varepsilon)\tau_i
&amp; (1+\varepsilon)\tau_i&lt;1 \\
0
&amp; (1+\varepsilon)\tau_i\geq 1
\end{array}
\right. &amp;
    D_i := \{(\tau_i,u_i)\in \mathbf{R}^{2} \mid \tau_i = 1\} \cup \{(\tau_i,u_i)\in \mathbf{R}^{2}\mid u_i = 1\}.
\end{array}$$" src="Example_fireflies_eq11792872177516633426.png" style="width:662px;height:54px;"/>
   </p>
   <h2 id="4">
    Simulink Model
   </h2>
   <p>
    The following diagram shows the Simulink model of two interconnected firefly subsystems.
   </p>
   <p>
    The interconnection diagram for this example is simpler than in the previous example
    <a href="Add">
     link
    </a>
    because now no external inputs are being considered. The only event that affects the flashing of a firefly is the flashing of the other firefly. The interconnection diagram can be seen here:
   </p>
   <img alt="" hspace="5" src="Example_fireflies_01.png" vspace="5"/>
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
<span class="keyword">function</span> taudot = f(tau, u)
    <span class="comment">% Flow map for firefly.</span>
    taudot = 1;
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
<span class="keyword">function</span> inC  = C(tau, u) 
    <span class="comment">% Flow set indicator function for firefly.</span>
    <span class="keyword">if</span> ((tau &gt;= 0) &amp;&amp; (tau &lt;= 1)) &amp;&amp; ((u &gt;= 0) &amp;&amp; (u &lt;= 1))  <span class="comment">% flow condition</span>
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
<span class="keyword">function</span> tauplus = g(tau, u, e)
    <span class="comment">% Jump map for firefly.</span>
    <span class="keyword">if</span> (1+e)*tau &lt; 1
        tauplus = (1+e)*tau;
    <span class="keyword">elseif</span> (1+e)*tau &gt;= 1
        tauplus = 0;
    <span class="keyword">else</span>
        tauplus = tau;   
    <span class="keyword">end</span>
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
<span class="keyword">function</span> inD  = D(tau, u) 
    <span class="comment">% Jump set indicator function for firefly.</span>
    <span class="keyword">if</span> (u &gt;= 1) || (tau &gt;= 1) <span class="comment">% jump condition</span>
        inD = 1;  <span class="comment">% report jump</span>
    <span class="keyword">else</span>
        inD = 0;  <span class="comment">% do not report jump</span>
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <h2 id="6">
    Example Output
   </h2>
   <p>
    A solution to the interconnection of hybrid systems
    <img alt="$\mathcal{H}_1$" src="Example_fireflies_eq10915717774803591671.png" style="width:17px;height:13px;"/>
    and
    <img alt="$\mathcal{H}_2$" src="Example_fireflies_eq00739713502411442416.png" style="width:18px;height:13px;"/>
    with
    <tt>
     T=15, J=15, rule = 1
    </tt>
    ,
    <img alt="$\varepsilon=0.3$" src="Example_fireflies_eq09667535162035882809.png" style="width:44px;height:10px;"/>
    is depicted in Figure~\ref{fig:fireflyH1H2}. Both the projection onto
    <img alt="$t$" src="Example_fireflies_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    and
    <img alt="$j$" src="Example_fireflies_eq06791872479074567463.png" style="width:6px;height:14px;"/>
    are shown. A solution to the hybrid system
    <img alt="$\mathcal{H}_1$" src="Example_fireflies_eq10915717774803591671.png" style="width:17px;height:13px;"/>
    is depicted in Figure~\ref{fig:fireflyH1}. A solution to the hybrid system
    <img alt="$\mathcal{H}_2$" src="Example_fireflies_eq00739713502411442416.png" style="width:18px;height:13px;"/>
    is depicted in Figure~\ref{fig:fireflyH2}.
   </p>
   <p>
    These simulations reflect the expected behavior of the interconnected hybrid systems. The fireflies initially flash out of phase with one another and then synchronize to flash in the same phase.
   </p>
   <img alt="" hspace="5" src="Example_fireflies_02.png" vspace="5"/>
   <img alt="" hspace="5" src="Example_fireflies_03.png" vspace="5"/>
   <img alt="" hspace="5" src="Example_fireflies_04.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Example 2: Synchronization of Two Fireflies
% In this example, two hybrid subsystems in Simulink are used to model a pair of fireflies
% that exhibit synchronization of their flashes.

%% 
% The files for this example are found in the <matlab:hybrid.internal.openHelp('MATLAB_packages') package>
% |hybrid.examples.fireflies|:
% 
% * <matlab:open('hybrid.examples.fireflies.initialize') initialize.m> 
% * <matlab:hybrid.examples.fireflies.fireflies fireflies.slx> 
% * <matlab:open('hybrid.examples.fireflies.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+fireflies')) |Examples\+hybrid\+examples\fireflies|>
% (clicking this link changes your working directory). 

%% 
% Consider a biological example of the synchronization of two fireflies
% flashing. The fireflies can be modeled mathematically as periodic oscillators
% which tend to synchronize their flashing until they are flashing in phase with
% each other. A state value of $\tau_i=1$ corresponds to a flash, and after each
% flash, the firefly automatically resets its internal timer (periodic cycle) to
% $\tau_i=0$. The synchronization of the fireflies can be modeled as an
% interconnection of two hybrid systems because every time one firefly flashes,
% the other firefly notices and jumps ahead in its internal timer $\tau$ by
% $(1+\varepsilon)\tau$, where $\varepsilon$ is a biologically determined
% coefficient. This happens until eventually both fireflies synchronize their
% internal timers and are flashing simultaneously.

%% Mathematical Model
% Each firefly can be modeled as a hybrid system given by
% 
% $$\begin{array}{ll}
% f_i(\tau_i,u_i) := 1, 
% & C_i := \{(\tau_i,u_i)\in \mathbf{R}^{2}\mid 0 \leq \tau_i \leq 1\}\cap
% \{(\tau_i,u_i)\in \mathbf{R}^{2}\mid 0 \leq u_i \leq 1\} \\
% g_i(\tau_i,u_i) :=
% \left\{
% \begin{array}{ll}
% (1+ \varepsilon)\tau_i
% & (1+\varepsilon)\tau_i<1 \\
% 0
% & (1+\varepsilon)\tau_i\geq 1
% \end{array}
% \right. &
%     D_i := \{(\tau_i,u_i)\in \mathbf{R}^{2} \mid \tau_i = 1\} \cup \{(\tau_i,u_i)\in \mathbf{R}^{2}\mid u_i = 1\}.
% \end{array}$$
%  

% Run the initialization script.
hybrid.examples.fireflies.initialize

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.fireflies.fireflies');
sim(simulink_model_path)
close_system
close all

% Construct HybridArc objects for the trajectory of each subsystem, 
% as computed by Simulink, so that we can use the plotting tools associated
% with HybridArcs, namely HybridPlotBuilder.
sol_1 = HybridArc(t1, j1, x1);
sol_2 = HybridArc(t2, j2, x2);

%% Simulink Model
% The following diagram shows the Simulink model of two interconnected
% firefly subsystems.
% 
% The interconnection diagram for this example is simpler than in the previous
% example <Add link> because now no external inputs are being considered. The only event
% that affects the flashing of a firefly is the flashing of the other firefly.
% The interconnection diagram can be seen here:

% Open .slx model. A screenshot of the subsystem will be
% automatically included in the published document.
example_name = 'fireflies';
model_path = ['hybrid.examples.', example_name ,'.', example_name];
open_system(which(model_path))

%%
% The Simulink blocks for the hybrid system in this example are included below.
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_1_7/f.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_1_7/C.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_1_7/g.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_1_7/D.m</include>

%% Example Output
% A solution to the interconnection of hybrid systems $\mathcal{H}_1$ and
% $\mathcal{H}_2$ with |T=15, J=15, rule = 1|, $\varepsilon=0.3$ is depicted in
% Figure~\ref{fig:fireflyH1H2}. Both the projection onto $t$ and $j$ are shown.
% A solution to the hybrid system $\mathcal{H}_1$ is depicted in
% Figure~\ref{fig:fireflyH1}. A solution to the hybrid system $\mathcal{H}_2$ is
% depicted in Figure~\ref{fig:fireflyH2}.    
% 
% These simulations reflect the expected behavior of the interconnected hybrid
% systems. The fireflies initially flash out of phase with one another and then
% synchronize to flash in the same phase.  

% Individual plots 
figure(1) % H1 Flows and Jumps        
clf                                   
subplot(2,1,1)   
hpb = HybridPlotBuilder();
hpb.color([0 0.447 0.741]).label('$\tau_1$').title('Firefly 1 (Flows)');
hpb.plotFlows(sol_1)
grid on                         
                                      
subplot(2,1,2)
hpb.title('Firefly 1 (Jumps)');
hpb.plotJumps(sol_1)     
grid on                                 
               
%%
figure(2) % H2 Flows and Jumps        
clf                            
subplot(2,1,1)   
hpb = HybridPlotBuilder();
hpb.color([0.85 0.325 0.098]).label('$\tau_2$').title('Firefly 2 (Flows)');
hpb.plotFlows(sol_2)
grid on                         
                                      
subplot(2,1,2)
hpb.title('Firefly 2 (Jumps)');
hpb.plotJumps(sol_2)     
grid on                                 
                                      
%%                                  
figure(3) % H1 and H2, Flows and Jumps
clf                  
                                
subplot(2,1,1)   
hpb = HybridPlotBuilder();
hpb.color('matlab').title('Fireflies (Flows)');
hpb.legend('Firefly 1 ($\tau_1$)').plotFlows(sol_1)
hold on
hpb.legend('Firefly 2 ($\tau_2$)').plotFlows(sol_2)                        
                                      
subplot(2,1,2)
hpb.color('matlab').title('Fireflies (Jumps)');
hpb.legend('Firefly 1 ($\tau_1$)').plotJumps(sol_1)
hold on
hpb.legend('Firefly 2 ($\tau_2)$').plotJumps(sol_2)   
xlim([0, 7])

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