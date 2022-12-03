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
    <img alt="$$
\begin{array}{l}
\dot{x}=A x,\\
y= M x
\end{array}
$$" src="Example_network_estimation_eq01189805027596277778.png" style="width:50px;height:32px;"/>
   </p>
   <p>
    where
    <img alt="$x \in \mathbf{R}^{n_P}$" src="Example_network_estimation_eq10790094028764599884.png" style="width:50px;height:11px;"/>
    is the state and
    <img alt="$y \in \mathbf{R}^{r_P}$" src="Example_network_estimation_eq17601103462533679725.png" style="width:49px;height:14px;"/>
    is the measured output. The output is digitally transmitted through a network. At the other end of the network, a computer receives the information and runs an algorithm that takes the measurements of
    <img alt="$y$" src="Example_network_estimation_eq14521328786523663806.png" style="width:7px;height:10px;"/>
    to estimate the state
    <img alt="$x$" src="Example_network_estimation_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    of the physical process.
   </p>
   <p>
    We consider an estimation algorithm with a state variable
    <img alt="$\hat{x} \in \mathbf{R}^{n_P}$" src="Example_network_estimation_eq14620691644431174518.png" style="width:50px;height:11px;"/>
    , which denotes the estimate of
    <img alt="$x$" src="Example_network_estimation_eq16247206711595679522.png" style="width:8px;height:7px;"/>
    , that is appropriately reset to a new value involving the information received. More precisely, denoting the transmission times by
    <img alt="$t_i$" src="Example_network_estimation_eq03068733977692115798.png" style="width:9px;height:12px;"/>
    and
    <img alt="$L$" src="Example_network_estimation_eq11651993296838524737.png" style="width:10px;height:10px;"/>
    a constant matrix to be designed, the estimation algorithm updates its state as follows
   </p>
   <p>
    <img alt="$$
\hat{x}^+=\hat{x}+L(y-M\hat{x})
$$" src="Example_network_estimation_eq03069945942094071498.png" style="width:133px;height:17px;"/>
   </p>
   <p>
    at every instant information is received. In between such events, the algorithm updates its state continuously so as to match the evolution of the state of the physical process, that is, via
   </p>
   <p>
    <img alt="$$
\dot{\hat{x}} = A \hat{x}
$$" src="Example_network_estimation_eq12294769281860018989.png" style="width:46px;height:14px;"/>
   </p>
   <p>
    Modeling the network as a hybrid system, which, in particular, assumes zero transmission delay, the state variables of the entire system are
    <img alt="$j_N$" src="Example_network_estimation_eq00373045545381521186.png" style="width:16px;height:14px;"/>
    ,
    <img alt="$\tau_N \in \mathbf{R}$" src="Example_network_estimation_eq07719200325305174178.png" style="width:47px;height:13px;"/>
    ,
    <img alt="$m_N \in \mathbf{R}^{r_P}$" src="Example_network_estimation_eq16477717695909667377.png" style="width:64px;height:13px;"/>
    , and
    <img alt="$x,\ \hat{x}\in \mathbf{R}^{n_P}$" src="Example_network_estimation_eq17080814266703990315.png" style="width:70px;height:14px;"/>
    . Then, transmissions occur when
    <img alt="$\tau_N \leq 0$" src="Example_network_estimation_eq14546702017603762680.png" style="width:43px;height:13px;"/>
    , at which events the state of the network is updated via
   </p>
   <p>
    <img alt="$$
\tau_N^+ \in [T^{*\min}_{N},T^{*\max}_{N}],\quad j_N^+ = j_N+1, \qquad m_N^+ = y
$$" src="Example_network_estimation_eq18039343669185494715.png" style="width:306px;height:18px;"/>
   </p>
   <p>
    and the state of the algorithm is updated via
    <img alt="$\hat{x}^+=\hat{x}+L(y-M\hat{x})$" src="Example_network_estimation_eq06765741232609190107.png" style="width:133px;height:16px;"/>
    . Note that since the state of the physical process does not change at such events, we can use the following trivial difference equation to update it at the network events:
   </p>
   <p>
    <img alt="$$
x^+ = x
$$" src="Example_network_estimation_eq11357611808412554880.png" style="width:44px;height:13px;"/>
   </p>
   <p>
    In between events, the state of the network is updated as
   </p>
   <p>
    <img alt="$$
\dot{\tau}_N = -1, \qquad \dot{j}_N,\dot{m}_N = 0
$$" src="Example_network_estimation_eq00984683332065699108.png" style="width:163px;height:17px;"/>
   </p>
   <p>
    the state of the algorithm changes continuously according to
    <img alt="$\dot{\hat{x}} = A \hat{x}$" src="Example_network_estimation_eq08388047288729052616.png" style="width:46px;height:14px;"/>
    , and the state of the physical process changes according to
    <img alt="$\dot{x}=A x , y= M x$" src="Example_network_estimation_eq11075781209766078035.png" style="width:105px;height:14px;"/>
    . Based on the equations above, we pick the following data for each of the subsystems in the Simulink Model:
   </p>
   <p>
    <b>
     Physical process:
    </b>
   </p>
   <p>
    <img alt="$$ \begin{array}{l@{}l}
f_P(x, u):= Ax + Bu, \quad
   &amp;C_P := \mathbf{R}^{n_p}\times\mathbf{R}, \\
G_P(x, u):= x, \quad
    &amp;D_P := \emptyset,\\
y = h(x) : =Mx
\end{array}$$" src="Example_network_estimation_eq11852906703054436761.png" style="width:251px;height:50px;"/>
   </p>
   <p>
    where
   </p>
   <p>
    <img alt="$$\begin{array}{l@{}l}
A =
\left[\begin{tabular}{cccc}
0&amp;1&amp;0&amp;0\\
-1&amp;0&amp;0&amp;0\\
-2&amp;1&amp;-1&amp;0\\
2&amp;-2&amp;0&amp;-2
\end{tabular}\right],\quad
B = \left[\begin{tabular}{c} 0\\0\\1\\0 \end{tabular}\right],\quad
M = \left[\begin{tabular}{cccc}1&amp;0&amp;0&amp;0\end{tabular}\right],
\end{array}$$" src="Example_network_estimation_eq07197155437663834835.png" style="width:446px;height:71px;"/>
   </p>
   <p>
    <img alt="$n_p=4$" src="Example_network_estimation_eq02542731846997058829.png" style="width:42px;height:14px;"/>
    ,
    <img alt="$r_p=1$" src="Example_network_estimation_eq02963583976149074394.png" style="width:38px;height:14px;"/>
    ,
    <img alt="$x \in\mathbf{R}^{n_p}$" src="Example_network_estimation_eq15196553749667981341.png" style="width:49px;height:11px;"/>
    ,
    <img alt="$y\in\mathbf{R}^{r_p}$" src="Example_network_estimation_eq02728536272302220408.png" style="width:46px;height:14px;"/>
    , and
    <img alt="$u\in\mathbf{R}$" src="Example_network_estimation_eq12807357889647964547.png" style="width:39px;height:11px;"/>
    .
   </p>
   <p>
    <b>
     Network:
    </b>
   </p>
   <p>
    <img alt="$$\begin{array}{l@{}l}
f(x_N, u_N):= \left[\begin{tabular}{c}
0\\0\\-1
\end{tabular}\right],\quad
   &amp;C := \{(x_N,u_N)\mid \tau_N \geq 0 \},\\
g(x_N, u_N):= \left[\begin{tabular}{c}
$u_N$ \\ $j_N +1$ \\  $\tau_r$
\end{tabular}\right],\quad
    &amp;D :=\{(x_N,u_N)\mid \tau_N \leq 0 \},\\
y_N = h(x_N) : =x_N
\end{array}$$" src="Example_network_estimation_eq02174874160877729110.png" style="width:350px;height:122px;"/>
   </p>
   <p>
    where
   </p>
   <p>
    <img alt="$\tau_r\in[T^{*\min}_{N},T^{*\max}_{N}]$" src="Example_network_estimation_eq07075814488105843170.png" style="width:116px;height:17px;"/>
    is a random variable that models the time in-between communication instances. Also, the sate and the input are given by
    <img alt="$x_N=(m_N,j_N,\tau_N)\in\mathbf{R}\times\mathbf{R}\times\mathbf{R}$" src="Example_network_estimation_eq10951096571138301487.png" style="width:210px;height:15px;"/>
    , and
    <img alt="$u_N=y\in\mathbf{R}^{r_p}$" src="Example_network_estimation_eq13435821654346032484.png" style="width:85px;height:14px;"/>
    , respectively.
   </p>
   <p>
    <b>
     Estimator:
    </b>
   </p>
   <p>
    <img alt="$$\begin{array}{ll}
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
\end{array}$$" src="Example_network_estimation_eq16041980566415392121.png" style="width:466px;height:71px;"/>
   </p>
   <p>
    where
    <img alt="$L$" src="Example_network_estimation_eq11651993296838524737.png" style="width:10px;height:10px;"/>
    , which is designed as in [1], is given by
   </p>
   <p>
    <img alt="$$\begin{array}{l}
L := \left[\begin{tabular}{c}
1 \\ -0.9433\\ -0.6773\\1.6274
\end{tabular}\right],
\end{array}$$" src="Example_network_estimation_eq10415313450339739429.png" style="width:122px;height:71px;"/>
   </p>
   <p>
    the input and the state are given by
    <img alt="$u_E = (x_N,v) = ((m_N,j_N,\tau_N),v)\in\mathbf{R}\times\mathbf{R}\times\mathbf{R}\times\mathbf{R}$" src="Example_network_estimation_eq13481821569123883034.png" style="width:328px;height:15px;"/>
    , and
    <img alt="$x_E=(\hat{x},j_E)\in\mathbf{R}^{4}\times\mathbf{R}$" src="Example_network_estimation_eq14261053008473841257.png" style="width:145px;height:17px;"/>
    , respectively. Notice that the estimator block (Estimator) in the Simulink Model is implemented using a regular hybrid system block with embedded functions.
   </p>
   <p>
    For each hybrid system in the Simulink Model (Continuous Process, network, and Estimator) we have the following Matlab embedded functions that describe the sets
    <img alt="$C$" src="Example_network_estimation_eq08596374860807106346.png" style="width:11px;height:11px;"/>
    and
    <img alt="$D$" src="Example_network_estimation_eq11414838477267473978.png" style="width:12px;height:10px;"/>
    and functions
    <img alt="$f$" src="Example_network_estimation_eq02527148203711597490.png" style="width:8px;height:14px;"/>
    and
    <img alt="$g$" src="Example_network_estimation_eq08202502916237421757.png" style="width:7px;height:10px;"/>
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
    <img alt="$z(0,0)=[1, 0.1, 1, 0.6]^\top, \hat{z}(0,0)=[-10, 0.5, 0, 0, 0]^\top$" src="Example_network_estimation_eq09490702603558303716.png" style="width:322px;height:17px;"/>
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
    <img alt="$t = T$" src="Example_network_estimation_eq06777127776330656107.png" style="width:36px;height:11px;"/>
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