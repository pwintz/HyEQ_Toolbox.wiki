<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Introduction to Cyber-physical Component Blocks
   </h1>
   <!--introduction-->
   <p>
    The HyEQ Toolbox includes a series of blocks that model elements of a cyber-physical system (CPS). Those models are special instances of the hybrid systems blocks described in the
    [[Introduction to the Simulink-based Simulator|Help_SimulinkLibrary]]
    , particularly the blocks that use embedded MATLAB functions. A cyber-physical system is given by the interconnection between a physical process,
    <i>
     the plant
    </i>
    , a computer algorithm used for control,
    <i>
     the controller
    </i>
    ; and  the subsystems needed to interconnect the plant and the controller, i.e.,
    <i>
     the interfaces, converters, and signal conditioners
    </i>
    . Most of the elements described in this section are presented in an extended form in [1].
   </p>
   <p>
    In these notes, the temporal evolution of the variables of a cyber-physical system are captured using dynamical models. In this document, we advocate that hybrid dynamical system models can be employed to capture the behavior of cyber-physical systems. More precisely, the evolution of the continuous variables is captured by
    <i>
     differential equations
    </i>
    while the evolution of the discrete variables is captured by
    <i>
     difference equations
    </i>
    . These equations are typically nonlinear due to the complexity of the dynamics of those variables. Furthermore, conditions determining the change of the continuous and discrete variables according to the said equations/inclusions can be conveniently captured by functions of the variables, inputs, and outputs. The following Simulink blocks for cyber-physical components are provided with the HyEQ simulator:
   </p>
   <p>
    <img src="images/CPS_components.png" style="width: 100%; max-height: 250px; object-fit: contain"/>
   </p>
   <!--/introduction-->
   <h2>
    Contents
   </h2>
   <div>
    <ul>
     <li>
      <a href="#1">
       Models of physical components
      </a>
     </li>
     <li>
      <a href="#2">
       Models of cyber components
      </a>
     </li>
     <li>
      <a href="#3">
       References
      </a>
     </li>
    </ul>
   </div>
   <h2 id="1">
    Models of physical components
   </h2>
   <p>
    The physical components of a cyber-physical system include the analog elements, physical systems, and the environment. Consider a model of a physical system given by a differential equation
    <img alt="$\dot{x} = f(x,u)$" src="CPS_Components_eq12671247656172066445.png" style="width:70px;height:15px;"/>
    and a output map
    <img alt="$y = h(x,u)$" src="CPS_Components_eq06697796395326696229.png" style="width:69px;height:15px;"/>
    . Among the many possible models available, we capture the dynamics of the physical components by using the hybrid systems framework by
   </p>
   <p>
    <img alt="$$
\begin{array}{ll}
\dot{x} = f(x,u), &amp; C := \mathbf{R}^n,\\
x^+ = g(x) =\emptyset, &amp;  D := \emptyset,\\
y = h(x,u)
\end{array}
$$" src="CPS_Components_eq08791831599613890444.png" style="width:167px;height:50px;"/>
   </p>
   <p>
    This model can be implemented with the Hybrid System with Inputs simulink block found
    [[at this link|Help_SimulinkLibrary]]
    .
   </p>
   <h2 id="2">
    Models of cyber components
   </h2>
   <p>
    The cyber components of a cyber-physical system include those in charge of performing computations, implementing algorithms, and transmitting digital data over networks. The tasks performed by the code (at the software level) and the logic-based mechanisms (at the circuit level) involve variables that only change at discrete events, not necessarily periodically.
   </p>
   <p>
    We denote the state variable of the cyber components by
    <img alt="$x_c \in \Upsilon$" src="CPS_Components_eq02043025457278444629.png" style="width:42px;height:14px;"/>
    , where
    <img alt="$\Upsilon \subset \mathbf{R}^{n_C}$" src="CPS_Components_eq10170494087134861850.png" style="width:54px;height:12px;"/>
    is the state space. The dynamics of
    <img alt="$\eta$" src="CPS_Components_eq00747499779863439571.png" style="width:7px;height:10px;"/>
    are defined by a difference equation with right-hand side defined by the map
    <img alt="$G_c$" src="CPS_Components_eq10106276704460470538.png" style="width:16px;height:14px;"/>
    . We let
    <img alt="$v \in {\cal V} \subset \mathbf{R}^{m_C}$" src="CPS_Components_eq12775969043068183327.png" style="width:82px;height:11px;"/>
    denote the input signals affecting the cyber components and
    <img alt="$\zeta\in\mathbf{R}^{r_C}$" src="CPS_Components_eq01159402472587128389.png" style="width:48px;height:14px;"/>
    to be the output defined by the output function
    <img alt="$\kappa$" src="CPS_Components_eq15898738225830852514.png" style="width:8px;height:7px;"/>
    , which is a function of the state
    <img alt="$x_c$" src="CPS_Components_eq01510524702635479221.png" style="width:13px;height:10px;"/>
    and of the input
    <img alt="$v$" src="CPS_Components_eq10084146807967347884.png" style="width:7px;height:7px;"/>
    . With these definitions, the general mathematical description of the cyber component is
   </p>
   <p>
    <img alt="$$
x_c^+ = G_c(x_c,v), \quad \zeta = \kappa(x_c,v)
$$" src="CPS_Components_eq17277649181308310463.png" style="width:186px;height:17px;"/>
   </p>
   <p>
    In certain cases, it would be needed to impose restrictions on the state and inputs to the cyber component. Such conditions can be modeled imposing that
    <img alt="$x_c$" src="CPS_Components_eq01510524702635479221.png" style="width:13px;height:10px;"/>
    and
    <img alt="$v$" src="CPS_Components_eq10084146807967347884.png" style="width:7px;height:7px;"/>
    belong to a subset of their state space, namely,
   </p>
   <p>
    <img alt="$$
(x_c,v) \in D_c \subset \Upsilon \times {\cal V}
$$" src="CPS_Components_eq14331370040663423664.png" style="width:132px;height:15px;"/>
   </p>
   <p>
    Next, we provide specific constructions of models of cyber components.
   </p>
   <p>
    <b>
     1. Pure Finite State Machines.
    </b>
    A finite state machine (FSM) or deterministic finite automaton (DFA) is a system with inputs, states, and outputs taking values from discrete sets that are updated at discrete transitions (or jumps) triggered by its inputs. Then, given a FSM and an initial state
    <img alt="$q_0 \in Q$" src="CPS_Components_eq15878248174464971570.png" style="width:41px;height:14px;"/>
    , a transition to a state
    <img alt="$q_1 = \delta(q_0,v)$" src="CPS_Components_eq10454231125390416526.png" style="width:75px;height:15px;"/>
    is performed when an input
    <img alt="$v \in \Sigma$" src="CPS_Components_eq16387380377610998227.png" style="width:35px;height:11px;"/>
    is applied to it. After the transition, the output of the FSM is updated to
    <img alt="$\kappa(q_1)$" src="CPS_Components_eq10171930711496976845.png" style="width:30px;height:15px;"/>
    . This mechanism can be captured by the difference equation
   </p>
   <p>
    <img alt="$$
  q^+ = \delta(q,v)  \qquad \zeta  = \kappa(q) \qquad (q,v) \in Q \times \Sigma
$$" src="CPS_Components_eq12525450632547038674.png" style="width:278px;height:17px;"/>
   </p>
   <p>
    This model captures the dynamics the model of the cyber components given above with
   </p>
   <p>
    <img alt="$$
  x_c = q, \qquad \Upsilon = Q, \qquad
  {\cal V} = \Sigma, \qquad G_c = \delta, \qquad D_c = \Upsilon\times{\cal V}
$$" src="CPS_Components_eq14142544227403795678.png" style="width:385px;height:14px;"/>
   </p>
   <p>
    Note that there is no notion of ordinary time
    <img alt="$t$" src="CPS_Components_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    associated with the FSM model above. An example of this model is presented in
    [[Finite State Machine|Example_4_1]]
    . In addition, the
    <tt>
     FSM
    </tt>
    block shown at the top of this page can be used to model these type of systems.
   </p>
   <p>
    <b>
     2. Analog-to-Digital Converters.
    </b>
    <i>
     Analog-to-digital converters
    </i>
    (ADCs), also called
    <i>
     sampling devices
    </i>
    , are commonly used to provide measurements of the physical systems to the cyber components. Their main function is to sample their input, which is usually the output of the sensors measuring the output
    <img alt="$y$" src="CPS_Components_eq14521328786523663806.png" style="width:7px;height:10px;"/>
    , at a given periodic rate
    <img alt="$T^*_s$" src="CPS_Components_eq03571276280948063075.png" style="width:16px;height:15px;"/>
    and to make these samples available to the embedded computer. A basic model for a sampling device consists of a timer state and a sample state.  When the timer reaches the value of the sampling time
    <img alt="$T^*_s$" src="CPS_Components_eq03571276280948063075.png" style="width:16px;height:15px;"/>
    , the timer is reset to zero and the sample state is updated with the inputs to the sampling device.
   </p>
   <p>
    The model for the sampling device we propose has both continuous and discrete dynamics. If the timer state has not reached
    <img alt="$T^*_s$" src="CPS_Components_eq03571276280948063075.png" style="width:16px;height:15px;"/>
    , then the dynamics are such that the timer state increases continuously with a constant, unitary rate. When
    <img alt="$T^*_s$" src="CPS_Components_eq03571276280948063075.png" style="width:16px;height:15px;"/>
    is reached, the timer state is reset to zero and the sample state is mapped to the inputs of the sampling device. To implement this mechanism, we employ a timer state
    <img alt="$\tau_s \in \mathbf{R}_{\geq}$" src="CPS_Components_eq02154975258264029647.png" style="width:50px;height:14px;"/>
    and a sample state
    <img alt="$m_s \in \mathbf{R}^{r_P}$" src="CPS_Components_eq12093413267726852349.png" style="width:59px;height:13px;"/>
    . The input to the sampling device is denoted by
    <img alt="$v_s \in \mathbf{R}^{r_p}$" src="CPS_Components_eq13128464792875046715.png" style="width:51px;height:13px;"/>
    . The model of the sampling devices is
   </p>
   <p>
    <img alt="$$
\begin{array}{ll}
  \left[\begin{array}{cc}
    \dot{\tau}_s, \\
    \dot{m}_s
  \end{array}\right] =
  \left[\begin{array}{cc}
    1 \\
    0
  \end{array}\right]
  &amp; \textrm{ when } \tau_s \in [0,T^*_s] \\
  \left[\begin{array}{cc}
   \tau_s^+ \\
   m_s^+
  \end{array}\right] =
  \left[\begin{array}{cc}
    0 \\
    v_s
  \end{array}\right]
  &amp; \textrm{ when } \tau_s \geq T^*_s
\end{array}
$$" src="CPS_Components_eq17569116120845131759.png" style="width:235px;height:71px;"/>
   </p>
   <p>
    In practice, there exists a time, usually called
    <i>
     the ADC acquisition time
    </i>
    , between the triggering of the ADC with the sampling device and the update of its output. Such a delay limits the number of samples per second that the ADC can provide. Additionally, an ADC can store and process finite-length digital words, which causes quantization. The model above omits effects such as acquisition delays and quantization effects, but those can be incorporated if needed. In particular, quantization effects can be added to the ADC model by replacing the update law for
    <img alt="$m_s$" src="CPS_Components_eq02856486674315621197.png" style="width:17px;height:10px;"/>
    to
    <img alt="$m_s^+ = \textrm{round}(v_s)$" src="CPS_Components_eq13414774381931653325.png" style="width:101px;height:16px;"/>
    , where
    <img alt="$\textrm{round}(v_s)$" src="CPS_Components_eq14202038075194331118.png" style="width:60px;height:15px;"/>
    is the closest number to
    <img alt="$v_s$" src="CPS_Components_eq03239686768900268463.png" style="width:11px;height:10px;"/>
    that the machine precision can represent.
   </p>
   <p>
    <b>
     3. Digital-to-Analog Converters.
    </b>
    The digital signals in the cyber components need to be converted to analog signals for their use in the physical world. A
    <i>
     Digital-to-analog converter
    </i>
    (DAC) performs such a task by converting digital signals into analog equivalents. One of the most common models for a DAC is the
    <i>
     zero-order hold
    </i>
    (ZOH) model. The output of a ZOH is updated at discrete time instants, typically periodically, and held constant in between updates, until new information is available at the next sampling time. We will model DACs as ZOH devices with dynamics similar to the ADC model. Let
    <img alt="$\tau_h\in\mathbf{R}_{\geq}$" src="CPS_Components_eq09041926590724040075.png" style="width:51px;height:14px;"/>
    be the timer state,
    <img alt="$m_h \in \mathbf{R}^{r_C}$" src="CPS_Components_eq09907549371371618324.png" style="width:60px;height:13px;"/>
    be the sample state (note that the value of
    <img alt="$h$" src="CPS_Components_eq16410644637423230129.png" style="width:8px;height:11px;"/>
    indicates the number of DACs in the interface), and
    <img alt="$v_h \in \mathbf{R}^{r_C}$" src="CPS_Components_eq06325945877337444532.png" style="width:54px;height:13px;"/>
    be the inputs of the DAC. Its operation is as follows. When
    <img alt="$\tau_h \leq 0$" src="CPS_Components_eq03605479010323334855.png" style="width:40px;height:13px;"/>
    , the timer state is reset to
    <img alt="$\tau_r$" src="CPS_Components_eq01503951237943575636.png" style="width:11px;height:9px;"/>
    and the sample state is updated with
    <img alt="$v_h$" src="CPS_Components_eq04076258683792126344.png" style="width:13px;height:10px;"/>
    (usually the output of the embedded computer), where
    <img alt="$\tau_r\in[T^{\textrm{min}},T^{\textrm{max}}]$" src="CPS_Components_eq05069300910685760789.png" style="width:118px;height:19px;"/>
    is a random variable that models the time in-between communication instants and
    <img alt="$T^{\textrm{min}}\leq T^{\textrm{max}}$" src="CPS_Components_eq13582944041060791607.png" style="width:94px;height:18px;"/>
    . A model that captures this mechanism is given by
   </p>
   <p>
    <img alt="$$
\begin{array}{ll}
  \left[\begin{array}{cc}
      \dot{\tau}_h \\
      \dot{m}_h
  \end{array}\right]
  \left[\begin{array}{cc}
      -1 \\
      0
  \end{array}\right]
&amp;\textrm{ when } \tau_h \in [T^{\textrm{min}},T^{\textrm{max}}] \\
  \left[\begin{array}{cc}
      \tau_h^+ \\
      m_h^+
  \end{array}\right]
  =
  \left[\begin{array}{cc}
      \tau_r \\
      v_h
  \end{array}\right]
&amp; \textrm{ when } \tau_h \leq T^{\textrm{min}}.
\end{array}
$$" src="CPS_Components_eq17718625835034094995.png" style="width:288px;height:71px;"/>
   </p>
   <p>
    <b>
     4. Digital Networks.
    </b>
    The information transfer between the physical and cyber components, or between subsystems within the cyber components, might occur over a digital communication network. The communication links bridging each of these components are not capable of continuously transmitting information, but rather, they can only transmit sampled (and quantized) information at discrete time instants. Combining the ideas in the models of the converters in the previous items, we propose a model of a  digital network link that has a variable that triggers the transfer of information provided at its input, and that stores that information until new information arrives. We assume that the transmission of information occurs at instants
    <img alt="$\{t_i\}_{i=1}^{i^*}$" src="CPS_Components_eq12647234885934681218.png" style="width:39px;height:17px;"/>
    ,
    <img alt="$i^* \in \mathbf{N}\cup \{\infty\}$" src="CPS_Components_eq05477847881037239141.png" style="width:86px;height:15px;"/>
    , satisfying
    <img alt="$T^{*\min}_{N} \leq t_{i+1}-t_i\,\leq T^{*\max}_{N}$" src="CPS_Components_eq09175999237052026156.png" style="width:164px;height:17px;"/>
    for all
    <img alt="$i\in \{1,2,\ldots, i^*-1\}$" src="CPS_Components_eq10902451926704122391.png" style="width:126px;height:15px;"/>
    where
    <img alt="$T^{*\min}_{N}$" src="CPS_Components_eq14717379143361137772.png" style="width:34px;height:17px;"/>
    and
    <img alt="$T^{*\max}_{N}$" src="CPS_Components_eq04126111144800731683.png" style="width:37px;height:15px;"/>
    are constants satisfying
    <img alt="$T^{*\min}_{N}, T^{*\max}_{N} \in [0,\infty]$" src="CPS_Components_eq03661447703281621415.png" style="width:132px;height:17px;"/>
    ,
    <img alt="$T^{*\min}_{N} \leq T^{*\max}_{N}$" src="CPS_Components_eq17187668463663276164.png" style="width:92px;height:17px;"/>
    , and
    <img alt="$i^*$" src="CPS_Components_eq07487182159580172219.png" style="width:10px;height:11px;"/>
    is the number of transmission events, which might be finite or infinite. The constant
    <img alt="$T^{*\min}_{N}$" src="CPS_Components_eq14717379143361137772.png" style="width:34px;height:17px;"/>
    determines the minimum possible time in between transmissions while the constant
    <img alt="$T^{*\max}_{N}$" src="CPS_Components_eq04126111144800731683.png" style="width:37px;height:15px;"/>
    defines the maximum amount of time elapsed between transmissions. In this way, a communication channel that allows transmission events at a high rate would have
    <img alt="$T^{*\min}_{N}$" src="CPS_Components_eq14717379143361137772.png" style="width:34px;height:17px;"/>
    small (zero for infinitely fast transmissions), while one with slow data rate would have
    <img alt="$T^{*\min}_{N}$" src="CPS_Components_eq14717379143361137772.png" style="width:34px;height:17px;"/>
    large. The constant
    <img alt="$T^{*\max}_{N}$" src="CPS_Components_eq04126111144800731683.png" style="width:37px;height:15px;"/>
    determines how often transmissions may take place. Note that the constants
    <img alt="$T^{*\min}_{N}$" src="CPS_Components_eq14717379143361137772.png" style="width:34px;height:17px;"/>
    and
    <img alt="$T^{*\max}_{N}$" src="CPS_Components_eq04126111144800731683.png" style="width:37px;height:15px;"/>
    can be generalized to functions so as to change according to other states or inputs.
   </p>
   <p>
    At every
    <img alt="$t_i$" src="CPS_Components_eq03068733977692115798.png" style="width:9px;height:12px;"/>
    , the information at the input
    <img alt="$v_N$" src="CPS_Components_eq02030359911590931465.png" style="width:16px;height:9px;"/>
    of the communication link is used to update the internal variable
    <img alt="$m_N$" src="CPS_Components_eq00437847752626400163.png" style="width:22px;height:9px;"/>
    , which is accessible at the output end of the network and remains constant between communication events. This internal variable acts as an information buffer, which can contain not only the latest piece of information transmitted but also previously transmitted information. A record of the number of communication events is logged in the internal variable
    <img alt="$j_N$" src="CPS_Components_eq00373045545381521186.png" style="width:16px;height:14px;"/>
    . At communication events, the value of
    <img alt="$j_N$" src="CPS_Components_eq00373045545381521186.png" style="width:16px;height:14px;"/>
    gets updated and remains constant in-between events. A mathematical model capturing the said mechanism is given by
   </p>
   <p>
    <img alt="$$
\begin{array}{ll}
  \left[\begin{array}{c}
    \dot{\tau}_N \\
    \dot{m}_N \\
    \dot{j}_N
  \end{array}\right]
  =
  \left[\begin{array}{c}
    -1 \\
    0 \\
    0
  \end{array}\right] &amp; \textrm{ when } \tau_N \in [0,T^{*\max}_{N}] \\ \\
  \left\{\begin{array}{c}
    \tau_N^+ \in [T^{*\min}_{N},T^{*\max}_{N}]  \\
    \left[\begin{array}{c}
        m_N^+  \\
        j_N^+
    \end{array}\right] =
    \left[\begin{array}{c}
        v_N \\
        j_N+1
    \end{array}\right]
  \end{array}\right. &amp;  \textrm{ when } \tau_N \leq 0
\end{array}
$$" src="CPS_Components_eq01081632803487820083.png" style="width:322px;height:125px;"/>
   </p>
   <p>
    Note that the update law for
    <img alt="$\tau_N$" src="CPS_Components_eq13315264584755726282.png" style="width:16px;height:9px;"/>
    at jumps is given in terms of a difference inclusion, which implies that the new value of
    <img alt="$\tau_N$" src="CPS_Components_eq13315264584755726282.png" style="width:16px;height:9px;"/>
    is taken from the set
    <img alt="$[T^{*\min}_{N},T^{*\max}_{N}]$" src="CPS_Components_eq03258222906249277482.png" style="width:84px;height:17px;"/>
    . The dimension of the states and the input would depend on the type of components that connect to and from it, and also the size of data transmitted and buffered. Similar to the models proposed for conversion, the model of the digital link does not include delays nor quantization, but such effects can be incorporated if needed.
   </p>
   <h2 id="3">
    References
   </h2>
   <p>
    [1] R. G. Sanfelice. CMPE142 Class Notes - Introduction  to Cyber-Physical Systems.
    <a href="https://hybrid.soe.ucsc.edu/cmpe149-249-2016">
     https://hybrid.soe.ucsc.edu/cmpe149-249-2016
    </a>
   </p>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Introduction to Cyber-physical Component Blocks
% The HyEQ Toolbox includes a series of blocks that model elements 
% of a cyber-physical system (CPS). Those models are special instances 
% of the hybrid systems blocks described in the
% <matlab:hybrid.internal.openHelp('Help_SimulinkLibrary') Introduction to the Simulink-based Simulator>, 
% particularly the blocks that use embedded MATLAB functions.
% A cyber-physical system is given by the interconnection between a physical process, 
% _the plant_, a computer algorithm used for control, _the controller_; 
% and  the subsystems needed to interconnect the plant and the controller, i.e., 
% _the interfaces, converters, and signal conditioners_. 
% Most of the elements described in this section are presented in an extended form in [1].
% 
% In these notes, the temporal evolution of the variables of a cyber-physical system
% are captured using dynamical models.
% In this document, we advocate that hybrid dynamical system models
% can be employed to capture the behavior of cyber-physical systems.
% More precisely, the evolution of the continuous variables is captured by 
% _differential equations_
% while the evolution of the discrete variables is captured by
% _difference equations_.
% These equations are typically nonlinear
% due to the complexity of the dynamics of those variables.
% Furthermore, conditions determining the change of 
% the continuous and discrete variables according to the said
% equations/inclusions can be conveniently captured by functions of the
% variables, inputs, and outputs.  
% The following Simulink blocks for cyber-physical components are provided with
% the HyEQ simulator: 
% 
% <html> 
% <img src="images/CPS_components.png"  style='width: 100%; max-height: 250px; object-fit: contain'> 
% </html>
% 

%% Models of physical components
% 
% The physical components of a cyber-physical system include the analog elements, 
% physical systems, and the environment. 
% Consider a model of a physical system given by a differential equation $\dot{x} = f(x,u)$ 
% and a output map $y = h(x,u)$. Among the many possible models available, 
% we capture the dynamics of the physical components
% by using the hybrid systems framework by
% 
% $$
% \begin{array}{ll}
% \dot{x} = f(x,u), & C := \mathbf{R}^n,\\
% x^+ = g(x) =\emptyset, &  D := \emptyset,\\
% y = h(x,u)
% \end{array}
% $$
% 
% This model can be implemented with the Hybrid System with Inputs simulink block found
% <matlab:hybrid.internal.openHelp('Help_SimulinkLibrary') at this link>.
% 
%% Models of cyber components
% 
% The cyber components of a cyber-physical system 	
% include those in charge of performing computations, 
% implementing algorithms, and transmitting digital data over networks.
% The tasks performed by the code (at the software level) 
% and the logic-based mechanisms (at the circuit level)
% involve variables that only change at discrete events, not necessarily periodically.
% 
% We denote the state
% variable of the cyber components by $x_c \in \Upsilon$, where $\Upsilon \subset \mathbf{R}^{n_C}$ is the state space. 
% The dynamics of $\eta$ are defined by a difference equation with
% right-hand side defined by the map $G_c$. 
% We let $v \in {\cal V} \subset \mathbf{R}^{m_C}$ denote the input signals affecting the cyber components
% and $\zeta\in\mathbf{R}^{r_C}$ to be the output defined by
% the output function $\kappa$, which is a function of the state $x_c$ and
% of the input $v$. With these definitions, the general mathematical
% description of the cyber component is
% 
% $$
% x_c^+ = G_c(x_c,v), \quad \zeta = \kappa(x_c,v)
% $$
% 
% In certain cases, it would be needed to impose restrictions on the state and inputs to the cyber component. 
% Such conditions can be modeled 
% imposing that $x_c$ and $v$ belong to a subset of their state space,
% namely,
% 
% $$
% (x_c,v) \in D_c \subset \Upsilon \times {\cal V}
% $$
% 
% Next, we provide specific constructions of models of cyber components.
% 
% *1. Pure Finite State Machines.*
% A finite state machine (FSM) or deterministic finite automaton (DFA) is a system with
% inputs, states, and outputs taking values from discrete sets 
% that are updated at discrete transitions (or jumps) triggered by its inputs. 
% Then, given a FSM and an initial state $q_0 \in Q$,  
% a transition to a state $q_1 = \delta(q_0,v)$ is performed
% when an input $v \in \Sigma$ is applied to it.
% After the transition, the output of the FSM is updated to $\kappa(q_1)$.
% This mechanism can be captured by the difference equation
% 
% $$ 
%   q^+ = \delta(q,v)  \qquad \zeta  = \kappa(q) \qquad (q,v) \in Q \times \Sigma
% $$
% 
% This model captures the dynamics the model of the cyber components 
% given above with 
% 
% $$
%   x_c = q, \qquad \Upsilon = Q, \qquad 
%   {\cal V} = \Sigma, \qquad G_c = \delta, \qquad D_c = \Upsilon\times{\cal V}
% $$
% 
% Note that there is no notion of ordinary time $t$ associated with the FSM model above. 
% An example of this model is presented in <matlab:hybrid.internal.openHelp('Example_4_1') Finite State Machine>.
% In addition, the |FSM| block shown at the top of this page can be used to model
% these type of systems. 
% 
% *2. Analog-to-Digital Converters.*
% _Analog-to-digital converters_ (ADCs), also called _sampling devices_,
% are commonly used to provide measurements of the physical systems
% to the cyber components. Their main function is to sample their input, which
% is usually the output of the sensors measuring 
% the output $y$, at a given periodic rate $T^*_s$ and to make these samples
% available to the embedded computer. A basic model for a sampling device
% consists of a timer state and a sample state.  When the timer reaches
% the value of the sampling time $T^*_s$, the timer is reset to zero and
% the sample state is updated with the inputs to the sampling device. 
% 
% The model for the sampling device we propose
% has both continuous and discrete dynamics.
% If the timer state has not reached $T^*_s$, then the dynamics are such that the timer state
% increases continuously with a constant, unitary rate. When $T^*_s$ is
% reached, the timer state is reset to zero and the sample state is
% mapped to the inputs of the sampling device. 
% To implement this mechanism, we employ a timer state 
% $\tau_s \in \mathbf{R}_{\geq}$ and a sample state $m_s \in \mathbf{R}^{r_P}$.
% The input to the sampling device is denoted by $v_s \in \mathbf{R}^{r_p}$. 
% The model of the sampling devices is
% 
% $$
% \begin{array}{ll}
%   \left[\begin{array}{cc} 
%     \dot{\tau}_s, \\ 
%     \dot{m}_s
%   \end{array}\right] =
%   \left[\begin{array}{cc} 
%     1 \\ 
%     0
%   \end{array}\right]
%   & \textrm{ when } \tau_s \in [0,T^*_s] \\ 
%   \left[\begin{array}{cc} 
%    \tau_s^+ \\  
%    m_s^+ 
%   \end{array}\right] =
%   \left[\begin{array}{cc} 
%     0 \\ 
%     v_s
%   \end{array}\right]
%   & \textrm{ when } \tau_s \geq T^*_s
% \end{array}
% $$
% 
% In practice,
% there exists a time, usually called _the ADC acquisition time_,
% between the triggering of the ADC with the sampling device and the update of its output. Such a
% delay limits the number of samples per second 
% that the ADC can provide. 
% Additionally, an ADC can store and process finite-length digital words, which causes quantization. 
% The model above omits effects such as acquisition delays
% and quantization effects, but those can be incorporated if needed.
% In particular, quantization effects can be added to the ADC model 
% by replacing the update law for $m_s$ to
% $m_s^+ = \textrm{round}(v_s)$, where $\textrm{round}(v_s)$ is the
% closest number to $v_s$ that the machine precision can represent.
% 
% *3. Digital-to-Analog Converters.*
% The digital signals in the cyber components need to be converted
% to analog signals for their use in the physical world.
% A _Digital-to-analog converter_ (DAC) performs such a task 
% by converting digital signals into analog equivalents.
% One of the most common models for a DAC
% is the _zero-order hold_ (ZOH) model. The output of a ZOH
% is updated at discrete time instants, typically periodically,
% and held constant in between updates, until new information is available at the
% next sampling time. We will model DACs as ZOH devices with dynamics
% similar to the ADC model. Let
% $\tau_h\in\mathbf{R}_{\geq}$ be the timer state, $m_h \in \mathbf{R}^{r_C}$ be the
% sample state (note that the value of $h$ indicates the number of DACs
% in the interface), and $v_h \in \mathbf{R}^{r_C}$ be the inputs of the DAC.
% Its operation is as follows. When $\tau_h \leq 0$, the timer state
% is reset to $\tau_r$ and the sample state is updated with $v_h$ (usually
% the output of the embedded computer), where $\tau_r\in[T^{\textrm{min}},T^{\textrm{max}}]$ 
% is a random variable that models the time in-between communication instants and 
% $T^{\textrm{min}}\leq T^{\textrm{max}}$. A model that captures this
% mechanism is given by
% 
% $$ 
% \begin{array}{ll}
%   \left[\begin{array}{cc} 
%       \dot{\tau}_h \\
%       \dot{m}_h
%   \end{array}\right]
%   \left[\begin{array}{cc} 
%       -1 \\ 
%       0
%   \end{array}\right]
% &\textrm{ when } \tau_h \in [T^{\textrm{min}},T^{\textrm{max}}] \\ 
%   \left[\begin{array}{cc} 
%       \tau_h^+ \\
%       m_h^+  
%   \end{array}\right]
%   =
%   \left[\begin{array}{cc} 
%       \tau_r \\
%       v_h
%   \end{array}\right]
% & \textrm{ when } \tau_h \leq T^{\textrm{min}}.
% \end{array}
% $$
% 
% *4. Digital Networks.*
% The information transfer between the physical and cyber components, or between 
% subsystems within the cyber components, might occur over a digital communication network.  
% The communication links bridging each of these components
% are not capable of continuously transmitting information, but rather,
% they can only transmit sampled (and quantized) information at discrete time instants.
% Combining the ideas in the models of the converters in the previous items, 
% we propose a model of a  digital network link that has a variable that 
% triggers the transfer of information provided at its input, and that
% stores that information until new information arrives.
% We assume that the transmission of information occurs at instants 
% $\{t_i\}_{i=1}^{i^*}$, $i^* \in \mathbf{N}\cup \{\infty\}$, satisfying
% $T^{*\min}_{N} \leq t_{i+1}-t_i\,\leq T^{*\max}_{N}$ for all $i\in \{1,2,\ldots, i^*-1\}$
% where $T^{*\min}_{N}$ and $T^{*\max}_{N}$ are constants satisfying 
% $T^{*\min}_{N}, T^{*\max}_{N} \in [0,\infty]$,
% $T^{*\min}_{N} \leq T^{*\max}_{N}$,
% and $i^*$ is the number of transmission events, which might be finite or infinite.
% The constant $T^{*\min}_{N}$ determines the minimum possible time in between 
% transmissions while the constant $T^{*\max}_{N}$ defines the maximum amount of time elapsed between transmissions.
% In this way, a communication channel that allows transmission events at a high rate
% would have $T^{*\min}_{N}$ small (zero for infinitely fast transmissions), 
% while one with slow data rate would have $T^{*\min}_{N}$ large.
% The constant $T^{*\max}_{N}$ determines
% how often transmissions may take place.
% Note that the constants $T^{*\min}_{N}$ and $T^{*\max}_{N}$ can be
% generalized to functions so as to change according to other states or inputs.
% 
% At every $t_i$, the information at the input $v_N$ of the
% communication link is used to update the internal variable 
% $m_N$, which is accessible at the output end of the network
% and remains constant between communication events.
% This internal variable acts as an information buffer, which
% can contain not only the latest piece of information transmitted
% but also previously transmitted information.
% A record of the number of communication events is logged in the internal variable $j_N$. 
% At communication events, the value of $j_N$ gets updated 
% and remains constant in-between events. 
% A mathematical model capturing the said mechanism is given by
% 
% $$ 
% \begin{array}{ll}
%   \left[\begin{array}{c} 
%     \dot{\tau}_N \\
%     \dot{m}_N \\
%     \dot{j}_N  
%   \end{array}\right] 
%   =
%   \left[\begin{array}{c} 
%     -1 \\
%     0 \\
%     0 
%   \end{array}\right] & \textrm{ when } \tau_N \in [0,T^{*\max}_{N}] \\ \\
%   \left\{\begin{array}{c}
%     \tau_N^+ \in [T^{*\min}_{N},T^{*\max}_{N}]  \\
%     \left[\begin{array}{c} 
%         m_N^+  \\
%         j_N^+ 
%     \end{array}\right] = 
%     \left[\begin{array}{c} 
%         v_N \\
%         j_N+1
%     \end{array}\right] 
%   \end{array}\right. &  \textrm{ when } \tau_N \leq 0
% \end{array}
% $$
% 
% Note that the update law for $\tau_N$ at jumps is given in terms of a difference inclusion,
% which implies that the new value of $\tau_N$ is taken from the set $[T^{*\min}_{N},T^{*\max}_{N}]$.
% The dimension of the states and the input would depend on 
% the type of components that connect to and from it, and also the size of data transmitted and buffered.
% Similar to the models proposed for conversion, 
% the model of the digital link does not include delays nor quantization, but
% such effects can be incorporated if needed. 

%% References
% [1] R. G. Sanfelice. CMPE142 Class Notes - Introduction  to Cyber-Physical
% Systems. <https://hybrid.soe.ucsc.edu/cmpe149-249-2016>

##### SOURCE END #####
-->
 </body>
</html>