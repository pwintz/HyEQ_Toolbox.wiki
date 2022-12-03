<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Example 4: Estimation Over a Network
   </h1>
   <!--introduction-->
   <p>
    In this example, a physical plant, its output digitally transmitted through a network, and a state estimator are modeled in Simulink as a hybrid system.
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
      <a href="#8">
       References
      </a>
     </li>
    </ul>
   </div>
   <p>
    The files for this example are found in the
    [[package|MATLAB_packages]]
    <tt>
     hybrid.examples.network_estimation
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      <a href="matlab:open('hybrid.examples.network_estimation.initialize')">
       initialize.m
      </a>
     </li>
     <li>
      <a href="matlab:hybrid.examples.network_estimation.network_est">
       network_est.slx
      </a>
     </li>
     <li>
      <a href="matlab:open('hybrid.examples.network_estimation.postprocess')">
       postprocess.m
      </a>
     </li>
    </ul>
   </div>
   <p>
    The contents of this package are located in
    <a href="matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+network_estimation'))">
     <tt>
      Examples\+hybrid\+examples\network_estimation
     </tt>
    </a>
    (clicking this link changes your working directory).
   </p>
   <h2 id="2">
    Mathematical Model
   </h2>
   <p>
    Consider a physical process given in terms of the state-space model
   </p>
   <p>
    $$
\begin{array}{l}
\dot{x}=A x,\\
y= M x
\end{array}
$$
   </p>
   <p>
    where
    $x \in \mathbf{R}^{n_P}$
    is the state and
    $y \in \mathbf{R}^{r_P}$
    is the measured output. The output is digitally transmitted through a network. At the other end of the network, a computer receives the information and runs an algorithm that takes the measurements of
    $y$
    to estimate the state
    $x$
    of the physical process.
   </p>
   <p>
    We consider an estimation algorithm with a state variable
    $\hat{x} \in \mathbf{R}^{n_P}$
    , which denotes the estimate of
    $x$
    , that is appropriately reset to a new value involving the information received. More precisely, denoting the transmission times by
    $t_i$
    and
    $L$
    a constant matrix to be designed, the estimation algorithm updates its state as follows
   </p>
   <p>
    $$
\hat{x}^+=\hat{x}+L(y-M\hat{x})
$$
   </p>
   <p>
    at every instant information is received. In between such events, the algorithm updates its state continuously so as to match the evolution of the state of the physical process, that is, via
   </p>
   <p>
    $$
\dot{\hat{x}} = A \hat{x}
$$
   </p>
   <p>
    Modeling the network as a hybrid system, which, in particular, assumes zero transmission delay, the state variables of the entire system are
    $j_N$
    ,
    $\tau_N \in \mathbf{R}$
    ,
    $m_N \in \mathbf{R}^{r_P}$
    , and
    $x,\ \hat{x}\in \mathbf{R}^{n_P}$
    . Then, transmissions occur when
    $\tau_N \leq 0$
    , at which events the state of the network is updated via
   </p>
   <p>
    $$
\tau_N^+ \in [T^{*\min}_{N},T^{*\max}_{N}],\quad j_N^+ = j_N+1, \qquad m_N^+ = y
$$
   </p>
   <p>
    and the state of the algorithm is updated via
    $\hat{x}^+=\hat{x}+L(y-M\hat{x})$
    . Note that since the state of the physical process does not change at such events, we can use the following trivial difference equation to update it at the network events:
   </p>
   <p>
    $$
x^+ = x
$$
   </p>
   <p>
    In between events, the state of the network is updated as
   </p>
   <p>
    $$
\dot{\tau}_N = -1, \qquad \dot{j}_N,\dot{m}_N = 0
$$
   </p>
   <p>
    the state of the algorithm changes continuously according to
    $\dot{\hat{x}} = A \hat{x}$
    , and the state of the physical process changes according to
    $\dot{x}=A x , y= M x$
    . Based on the equations above, we pick the following data for each of the subsystems in the Simulink Model:
   </p>
   <p>
    <b>
     Physical process:
    </b>
   </p>
   <p>
    $$ \begin{array}{l@{}l}
f_P(x, u):= Ax + Bu, \quad
   &amp;C_P := \mathbf{R}^{n_p}\times\mathbf{R}, \\
G_P(x, u):= x, \quad
    &amp;D_P := \emptyset,\\
y = h(x) : =Mx
\end{array}$$
   </p>
   <p>
    where
   </p>
   <p>
    $$\begin{array}{l@{}l}
A =
\left[\begin{tabular}{cccc}
0&amp;1&amp;0&amp;0\\
-1&amp;0&amp;0&amp;0\\
-2&amp;1&amp;-1&amp;0\\
2&amp;-2&amp;0&amp;-2
\end{tabular}\right],\quad
B = \left[\begin{tabular}{c} 0\\0\\1\\0 \end{tabular}\right],\quad
M = \left[\begin{tabular}{cccc}1&amp;0&amp;0&amp;0\end{tabular}\right],
\end{array}$$
   </p>
   <p>
    $n_p=4$
    ,
    $r_p=1$
    ,
    $x \in\mathbf{R}^{n_p}$
    ,
    $y\in\mathbf{R}^{r_p}$
    , and
    $u\in\mathbf{R}$
    .
   </p>
   <p>
    <b>
     Network:
    </b>
   </p>
   <p>
    $$\begin{array}{l@{}l}
f(x_N, u_N):= \left[\begin{tabular}{c}
0\\0\\-1
\end{tabular}\right],\quad
   &amp;C := \{(x_N,u_N)\mid \tau_N \geq 0 \},\\
g(x_N, u_N):= \left[\begin{tabular}{c}
$u_N$ \\ $j_N +1$ \\  $\tau_r$
\end{tabular}\right],\quad
    &amp;D :=\{(x_N,u_N)\mid \tau_N \leq 0 \},\\
y_N = h(x_N) : =x_N
\end{array}$$
   </p>
   <p>
    where
   </p>
   <p>
    $\tau_r\in[T^{*\min}_{N},T^{*\max}_{N}]$
    is a random variable that models the time in-between communication instances. Also, the sate and the input are given by
    $x_N=(m_N,j_N,\tau_N)\in\mathbf{R}\times\mathbf{R}\times\mathbf{R}$
    , and
    $u_N=y\in\mathbf{R}^{r_p}$
    , respectively.
   </p>
   <p>
    <b>
     Estimator:
    </b>
   </p>
   <p>
    $$\begin{array}{ll}
f(x_E, u_E):=
\left[\begin{tabular}{cc}
$A$ &amp;0 \\ 0 &amp; 0
\end{tabular}\right]x_E + \left[\begin{tabular}{c}
$B$\\0
\end{tabular}\right]v,\quad
   &amp;C := \{(x_E,u_E) \mid j_E = j_N \},\\
g((\hat{x},j_E), u_E):= \left[\begin{tabular}{c}
$\hat{x} + L(m_N-M\hat{x})$\\
$j_N$
\end{tabular}\right],\quad
    &amp;D :=\{(x,u) \mid j_E\in\mathbf{N}\setminus j_N\},
\end{array}$$
   </p>
   <p>
    where
    $L$
    , which is designed as in [1], is given by
   </p>
   <p>
    $$\begin{array}{l}
L := \left[\begin{tabular}{c}
1 \\ -0.9433\\ -0.6773\\1.6274
\end{tabular}\right],
\end{array}$$
   </p>
   <p>
    the input and the state are given by
    $u_E = (x_N,v) = ((m_N,j_N,\tau_N),v)\in\mathbf{R}\times\mathbf{R}\times\mathbf{R}\times\mathbf{R}$
    , and
    $x_E=(\hat{x},j_E)\in\mathbf{R}^{4}\times\mathbf{R}$
    , respectively. Notice that the estimator block (Estimator) in the Simulink Model is implemented using a regular hybrid system block with embedded functions.
   </p>
   <p>
    For each hybrid system in the Simulink Model (Continuous Process, network, and Estimator) we have the following Matlab embedded functions that describe the sets
    $C$
    and
    $D$
    and functions
    $f$
    and
    $g$
    .
   </p>
   <h2 id="3">
    Steps to Run Model
   </h2>
   <p>
    The following procedure is used to simulate the example using the model in the file
    <tt>
     network_est.slx
    </tt>
    :
   </p>
   <div>
    <ul>
     <li>
      Open
      <a href="matlab:hybrid.examples.network_estimation.network_est">
       <tt>
        network_est.slx
       </tt>
      </a>
      in Simulink.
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
    The following diagram shows the Simulink model of the estimator over a network example. The contents of the blocks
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
   <img alt="" hspace="5" src="Example_network_estimation_01.png" vspace="5"/>
   <p>
    The Simulink blocks for the hybrid systems in this example are included below.
   </p>
   <p>
    <h3>
     Continuous Process:
    </h3>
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
<span class="keyword">function</span> zdot = f(z, u, parameters)
    <span class="comment">% Flow map for Estimation over a network</span>
    
    A = parameters.A;
    B = parameters.B;

    zdot = A*z + B*u;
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
<span class="keyword">function</span> inC = C(x, u, parameters) <span class="comment">%#ok&lt;INUSD&gt;</span>
    <span class="comment">% Flow set indicator function.</span>
    inC = 1;
<span class="keyword">end</span>

</pre>
   <p>
    For more info about
    <i>
     Continuous-time Plant
    </i>
    blocks, such as
    <b>
     Continuous Process
    </b>
    , see
    [[here|CPS_continuous_plant]]
    .
   </p>
   <p>
    <h3>
     Network:
    </h3>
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
    <span class="comment">% Network flow map</span>
    n = length(u); <span class="comment">% measured input size</span>

    msdot = zeros(n,1); <span class="comment">% measured continuous dynamics</span>
    jdot = 0;
    tau_sdot = -1; <span class="comment">% Timer tau_s</span>
    xdot = [msdot; jdot; tau_sdot];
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
<span class="keyword">function</span> inC = C(x, vs, T_max) 
    <span class="comment">% Flow set indicator function</span>
    tau_s = x(end); <span class="comment">% timer state</span>

    <span class="keyword">if</span> tau_s &gt;= 0 &amp;&amp; tau_s &lt;= T_max
        inC = 1; <span class="comment">% report flow</span>
    <span class="keyword">elseif</span> tau_s&gt; T_max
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
<span class="keyword">function</span> xplus = g(x, vs, measurement_times)
    <span class="comment">% Jump map for network.</span>

    n = length(vs); <span class="comment">% input size</span>
    j = x(n+1);
    msplus = vs; <span class="comment">% output = measured input</span>
    <span class="comment">% The value tau_s is updated as a function of vs.</span>
    tau_splus = measurement_times(j+1); <span class="comment">% Timer tau_s</span>
    j_plus = j+1;
    xplus = [msplus; j_plus; tau_splus];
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
<span class="keyword">function</span> inD  = D(x, vs) 
    <span class="comment">% Jump set indicator function for network</span>
    tau_s = x(end); <span class="comment">% timer state</span>

    <span class="keyword">if</span> tau_s&gt;=0
        inD = 0; <span class="comment">% do not report jump</span>
    <span class="keyword">elseif</span> tau_s&lt;= 0
        inD = 1; <span class="comment">% report jump</span>
    <span class="keyword">else</span>
        inD = 0;
    <span class="keyword">end</span>
<span class="keyword">end</span>

</pre>
   <p>
    <h3>
     Estimator:
    </h3>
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
<span class="keyword">function</span> xdot = f(x, v, parameters)
    <span class="comment">% Estimator flow map for Estimation over a network</span>
    A = parameters.A;
    B = parameters.B;
    n = length(A);
    u = v(end);
    z = x(1:n);
    jdot = 0;
    zdot = A*z + B*u;
    xdot = [zdot; jdot];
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
<span class="keyword">function</span> inC  = C(x, v) 
    <span class="comment">% Estimator flow set for Estimation over a network</span>
    j = x(end); <span class="comment">% internal communication memory event</span>
    jnet = v(end-2); <span class="comment">% communication event</span>

    <span class="keyword">if</span> j == jnet
        inC = 1; <span class="comment">% report flow</span>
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
<span class="keyword">function</span> xplus = g(x, v, parameters)
    <span class="comment">% Estimator jump map for Estimation over a network</span>
    A = parameters.A;
    M = parameters.M;
    L = parameters.L;

    n = length(A);
    z = x(1:n);
    jnet = v(end-2); <span class="comment">% communication event</span>
    y = v(1:end-3);

    jplus = jnet;
    zplus = z + L*(y-M*z);
    xplus = [zplus; jplus];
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
<span class="keyword">function</span> inD  = D(x, v) 
    <span class="comment">% Estimator jump set for Estimation over a network</span>
    j = x(end); <span class="comment">% internal communication memory event</span>
    jnet = v(end-2); <span class="comment">% communication event</span>

    <span class="keyword">if</span> j ~= jnet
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
    The solution to the estimation over network system from
    $z(0,0)=[1, 0.1, 1, 0.6]^\top, \hat{z}(0,0)=[-10, 0.5, 0, 0, 0]^\top$
    , u(t)=50*sin(0.1*t),and with
    <tt>
     T=30
    </tt>
    ,
    <tt>
     J=100
    </tt>
    ,
    <tt>
     rule=1
    </tt>
    shows that the estimated state approaches the system's state before
    $t = T$
    , with a small error.
   </p>
   <img alt="" hspace="5" src="Example_network_estimation_02.png" vspace="5"/>
   <h2 id="8">
    References
   </h2>
   <p>
    [1] F. Ferrante, F. Gouaisbaut, R. G. Sanfelice, and S. Tarbouriech. State estimation of linear systems in the presence of sporadic measurements. Automatica, 73:101–109, November 2016.
   </p>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Example 4: Estimation Over a Network
% In this example, a physical plant, its output digitally transmitted 
% through a network, and a state estimator are 
% modeled in Simulink as a hybrid system.

%% 
% The files for this example are found in the <matlab:hybrid.internal.openHelp('MATLAB_packages') package>
% |hybrid.examples.network_estimation|:
% 
% * <matlab:open('hybrid.examples.network_estimation.initialize') initialize.m> 
% * <matlab:hybrid.examples.network_estimation.network_est network_est.slx>
% * <matlab:open('hybrid.examples.network_estimation.postprocess') postprocess.m> 
% 
% The contents of this package are located in
% <matlab:cd(hybrid.getFolderLocation('Examples','+hybrid','+examples','+network_estimation')) |Examples\+hybrid\+examples\network_estimation|>
% (clicking this link changes your working directory). 

%% Mathematical Model
% 
% Consider a physical process given in terms of the state-space model
%
% $$
% \begin{array}{l}
% \dot{x}=A x,\\
% y= M x
% \end{array}  
% $$
%
% where $x \in \mathbf{R}^{n_P}$ is the state and $y \in \mathbf{R}^{r_P}$ is the measured output.
% The output is digitally transmitted through a network.
% At the other end of the network, a computer receives the information
% and runs an algorithm that takes the measurements of 
% $y$ to estimate the state $x$ of the physical process.
% 
% We consider an estimation algorithm with a state variable $\hat{x} \in \mathbf{R}^{n_P}$,
% which denotes the estimate of $x$, that is appropriately reset
% to a new value involving the information received.
% More precisely, denoting the transmission times by $t_i$
% and $L$ a constant matrix to be designed,
% the estimation algorithm updates its state as follows
%
% $$
% \hat{x}^+=\hat{x}+L(y-M\hat{x})
% $$
%
% at every instant information is received.
% In between such events, the algorithm
% updates its state continuously so as to match the evolution
% of the state of the physical process, that is, via
%
% $$
% \dot{\hat{x}} = A \hat{x}
% $$
%
% Modeling the network as a hybrid system,
% which, in particular, assumes zero transmission delay,
% the state variables of the entire system are 
% $j_N$, $\tau_N \in \mathbf{R}$, $m_N \in \mathbf{R}^{r_P}$, and $x,\ \hat{x}\in \mathbf{R}^{n_P}$.  
% Then, transmissions occur when $\tau_N \leq 0$, 
% at which events the state of the network is updated via
%
% $$
% \tau_N^+ \in [T^{*\min}_{N},T^{*\max}_{N}],\quad j_N^+ = j_N+1, \qquad m_N^+ = y
% $$
%
% and the state of the algorithm is updated via $\hat{x}^+=\hat{x}+L(y-M\hat{x})$.
% Note that since the state of the physical process does not change at such
% events, we can use the following trivial difference equation to update it at the
% network events:
%
% $$
% x^+ = x
% $$
%
% In between events, the state of the network is updated as
%
% $$
% \dot{\tau}_N = -1, \qquad \dot{j}_N,\dot{m}_N = 0
% $$
%
% the state of the algorithm changes continuously according to $\dot{\hat{x}} = A \hat{x}$, and the 
% state of the physical process changes according to $\dot{x}=A x , y= M x$.
% Based on the equations above, we pick the following data for each of the subsystems in the Simulink Model:
% 
% 
% *Physical process:*
%
% $$ \begin{array}{l@{}l}
% f_P(x, u):= Ax + Bu, \quad
%    &C_P := \mathbf{R}^{n_p}\times\mathbf{R}, \\
% G_P(x, u):= x, \quad
%     &D_P := \emptyset,\\ 
% y = h(x) : =Mx
% \end{array}$$
%
% where 
%
% $$\begin{array}{l@{}l}
% A = 
% \left[\begin{tabular}{cccc} 
% 0&1&0&0\\
% -1&0&0&0\\
% -2&1&-1&0\\
% 2&-2&0&-2
% \end{tabular}\right],\quad
% B = \left[\begin{tabular}{c} 0\\0\\1\\0 \end{tabular}\right],\quad
% M = \left[\begin{tabular}{cccc}1&0&0&0\end{tabular}\right],
% \end{array}$$
%
% $n_p=4$, $r_p=1$, $x \in\mathbf{R}^{n_p}$, $y\in\mathbf{R}^{r_p}$, and $u\in\mathbf{R}$.
% 
% *Network:* 
% 
% $$\begin{array}{l@{}l}
% f(x_N, u_N):= \left[\begin{tabular}{c}
% 0\\0\\-1
% \end{tabular}\right],\quad 
%    &C := \{(x_N,u_N)\mid \tau_N \geq 0 \},\\
% g(x_N, u_N):= \left[\begin{tabular}{c}
% $u_N$ \\ $j_N +1$ \\  $\tau_r$ 
% \end{tabular}\right],\quad 
%     &D :=\{(x_N,u_N)\mid \tau_N \leq 0 \},\\
% y_N = h(x_N) : =x_N
% \end{array}$$
%
% where 
%
% $\tau_r\in[T^{*\min}_{N},T^{*\max}_{N}]$ is a random variable that models the time in-between communication instances. Also, the sate and the input are given by $x_N=(m_N,j_N,\tau_N)\in\mathbf{R}\times\mathbf{R}\times\mathbf{R}$, and $u_N=y\in\mathbf{R}^{r_p}$, respectively.
%
% *Estimator:*
%
% $$\begin{array}{ll}
% f(x_E, u_E):= 
% \left[\begin{tabular}{cc}
% $A$ &0 \\ 0 & 0
% \end{tabular}\right]x_E + \left[\begin{tabular}{c}
% $B$\\0
% \end{tabular}\right]v,\quad
%    &C := \{(x_E,u_E) \mid j_E = j_N \},\\ 
% g((\hat{x},j_E), u_E):= \left[\begin{tabular}{c}
% $\hat{x} + L(m_N-M\hat{x})$\\
% $j_N$
% \end{tabular}\right],\quad
%     &D :=\{(x,u) \mid j_E\in\mathbf{N}\setminus j_N\},
% \end{array}$$
%
% where $L$, which is designed as in [1], is given by
%
% $$\begin{array}{l}
% L := \left[\begin{tabular}{c} 
% 1 \\ -0.9433\\ -0.6773\\1.6274
% \end{tabular}\right],
% \end{array}$$
%
% the input and the state are given by $u_E = (x_N,v) = ((m_N,j_N,\tau_N),v)\in\mathbf{R}\times\mathbf{R}\times\mathbf{R}\times\mathbf{R}$, 
% and $x_E=(\hat{x},j_E)\in\mathbf{R}^{4}\times\mathbf{R}$, respectively. 
% Notice that the estimator block (Estimator) in the Simulink Model 
% is implemented using a regular hybrid system block with embedded functions.
% 
% 
% 
% For each hybrid system in the Simulink Model (Continuous Process, network, and Estimator) we have the following Matlab embedded functions that describe the sets $C$ and $D$ and functions $f$ and $g$.

%% Steps to Run Model
% 
% The following procedure is used to simulate the example using the model in the file |network_est.slx|:
% 
% * Open
% <matlab:hybrid.examples.network_estimation.network_est |network_est.slx|> 
% in Simulink.   
% * Double-click the block labeled _Double Click to Initialize_.
% * To start the simulation, click the _run_ button or select |Simulation>Run|.
% * Once the simulation finishes, click the block labeled _Double Click to Plot
% Solutions_. Several plots of the computed solution will open.

% Run the initialization script.
hybrid.examples.network_estimation.initialize

% Set seed for random number generator so we have reproducable outputs.
rng(2)

% Run the Simulink model.
warning('off','Simulink:Commands:LoadingOlderModel')
simulink_model_path = which('hybrid.examples.network_estimation.network_est');
sim(simulink_model_path)
close_system
close all

% Convert the values t, j, and x output by the simulation into a HybridArc object.
solz = HybridArc(tz, jz, z);
solhatz = HybridArc(thatz, jhatz, hatz);

%% Simulink Model
% The following diagram shows the Simulink model of the estimator over a network example. The
% contents of the blocks *flow map* |f|, *flow set* |C|, etc., are shown below. 
% When the Simulink model is open, the blocks can be viewed and modified by
% double clicking on them.

% Open .slx model. A screenshot of the subsystem will be
% automatically included in the published document.
model_path = 'hybrid.examples.network_estimation.network_est';
open_system(which(model_path))
 
%%
% The Simulink blocks for the hybrid systems in this example are included below.
%
% <html><h3>Continuous Process:</h3></html>
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_CPS_Network/f.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_CPS_Network/C.m</include>
% 
% For more info about _Continuous-time Plant_ blocks, such as *Continuous
% Process*, see 
% <matlab:hybrid.internal.openHelp('CPS_continuous_plant') here>.
%
% <html><h3>Network:</h3></html>
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_CPS_Network/f_network.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_CPS_Network/C_network.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_CPS_Network/g_network.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_CPS_Network/D_network.m</include>
%
% <html><h3>Estimator:</h3></html>
%
% *flow map* |f| *block*
% 
% <include>src/Matlab2tex_CPS_Network/f_Estimator.m</include>
%
% *flow set* |C| *block*
% 
% <include>src/Matlab2tex_CPS_Network/C_Estimator.m</include>
%
% *jump map* |g| *block*
% 
% <include>src/Matlab2tex_CPS_Network/g_Estimator.m</include>
%
% *jump set* |D| *block*
% 
% <include>src/Matlab2tex_CPS_Network/D_Estimator.m</include>
%

%% Example Output
% The solution to the estimation over network system from 
% $z(0,0)=[1, 0.1, 1, 0.6]^\top, \hat{z}(0,0)=[-10, 0.5, 0, 0, 0]^\top$, 
% u(t)=50*sin(0.1*t),and with |T=30|, |J=100|, |rule=1| shows that the estimated
% state approaches the system's state before $t = T$, with a small error.
f = figure(1);
clf
f.Position = [100 100 740 500]; % Increase width
hpb = HybridPlotBuilder().subplots('on').color('matlab');
hpb.legend({'System state $x_1$','System state $x_2$',...
    'System state $x_3$','System state $x_4$'},'Location', 'best')...
    .plotFlows(solz) 
hold on
hpb.legend({'Estimation $\hat{x}_1$',...
    'Estimation $\hat{x}_2$','Estimation $\hat{x}_3$',...
    'Estimation $\hat{x}_4$'},'Location', 'eastoutside')...
    .plotFlows(solhatz.select(1:4)) 

%% 

% Close the Simulink file.
close_system 
warning('on','Simulink:Commands:LoadingOlderModel') % Renable warning.

% Navigate to the doc/ directory so that code is correctly included with
% "<include>src/...</include>" commands.
cd(hybrid.getFolderLocation('doc')) 

%% References
% [1] F. Ferrante, F. Gouaisbaut, R. G. Sanfelice, and S. Tarbouriech. State estimation of linear systems in
% the presence of sporadic measurements. Automatica, 73:101â€“109, November 2016.

##### SOURCE END #####
-->
 </body>
</html>