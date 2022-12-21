<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Hybrid Equations Toolbox Help
   </h1>
   <p>
    The Hybrid Equation (HyEQ) Toolbox provides methods in MATLAB and Simulink for computing and plotting numerical solutions to hybrid dynamical systems.
   </p>
   <h2>
    Contents
   </h2>
   <div>
    <ul>
     <li>
      <a href="#1">
       Where to Start
      </a>
     </li>
     <li>
      <a href="#2">
       Getting Help
      </a>
     </li>
     <li>
      <a href="#3">
       Table of Contents for HyEQ Toolbox Help
      </a>
     </li>
    </ul>
   </div>
   <h2 id="1">
    Where to Start
   </h2>
   <p>
    Depending on your prior experience one of the following pages would be a good place to start learning how to use the HyEQ Toolbox.
   </p>
   <div>
    <ul>
     <li>
      If you are unfamiliar with hybrid systems, read
      [[Introduction to Hybrid Systems|intro_to_hybrid_systems]]
      for a brief introduction to the mathematical modeling of hybrid systems.
     </li>
     <li>
      For users of HyEQ Toolbox version 2.40 (and earlier versions), see
      [[the guide to quickly converting old code to use new features|ConvertingLegacyCodeToVersion3_demo]]
      .
     </li>
     <li>
      All others should start with the documentation for the
      [[HyEQ MATLAB library|TOC_matlab]]
      or the
      [[HyEQ Simulink library|TOC_simulink]]
      .
     </li>
    </ul>
   </div>
   <p>
    A full list of HyEQ Toolbox help pages is given below.
   </p>
   <h2 id="2">
    Getting Help
   </h2>
   <p>
    To learn more about a particular component of the toolbox, execute
    <tt>help [name]</tt>
    or
    <tt>doc [name]</tt>
    in the MATLAB command window, where
    <tt>[name]</tt>
    is the name of a class, function, or package (
    <tt>help</tt>
    prints a short description and
    <tt>doc</tt>
    opens the documentation page). For example, to learn about
    <tt>HybridSystem</tt>
    , run
   </p>
   <pre class="language-matlab">help HybridSystem
</pre>
   <p>
    or
   </p>
   <pre class="language-matlab">doc HybridSystem
</pre>
   <p>
    To report a problem, request a feature, or ask for help,
    <a href="https://github.com/pnanez/HyEQ_Toolbox/issues/new">
     submit an issue
    </a>
    on our GitHub repository.
   </p>
   <h2 id="3">
    Table of Contents for HyEQ Toolbox Help
   </h2>
   <p>
    A list of help topics is given below.
   </p>
   <div>
    <ul>
     <li>
      [[Introduction to Hybrid Systems|intro_to_hybrid_systems]]
     </li>
    </ul>
   </div>
   <p>
    <h3>
     The Hybrid Equations MATLAB Library
    </h3>
   </p>
   <p>
    The following pages contain introductory guides for how to use the MATLAB-based portion of the Hybrid Equations Toolbox.
   </p>
   <div>
    <ul>
     <li>
      [[Creating and Simulating Hybrid Systems|HybridSystem_demo]]
     </li>
     <li>
      [[Plotting Hybrid Arcs|HybridPlotBuilder_demo]]
     </li>
     <li>
      [[Creating and Simulating Composite Hybrid Subsystems|CompositeHybridSystem_demo]]
     </li>
     <li>
      [[Updating Code Designed for HyEQ Toolbox v2.04 to Use v3.0 Features.|ConvertingLegacyCodeToVersion3_demo]]
     </li>
     <li>
      [[Example: Composite Hybrid System with Zero-order Hold Subsystem.|MATLAB_ZOH_example_demo]]
     </li>
     <li>
      [[Example: Composite Hybrid System with Switched Subsystem.|MATLAB_switched_system_example_demo]]
     </li>
    </ul>
   </div>
   <p>
    <h3>
     The Hybrid Equations Simulink Library
    </h3>
   </p>
   <p>
    The following pages describe how to use the Simulink-based portion of the Hybrid Equations Toolbox.
   </p>
   <div>
    <ul>
     <li>
      [[Introduction to HyEQ Simulink library.|Help_SimulinkLibrary]]
     </li>
     <li>
      [[Example: Hybrid System with External Functions (Bouncing Ball)|Help_bouncing_ball]]
     </li>
     <li>
      [[Example: Hybrid System with Embedded Functions (Bouncing Ball with Input)|Help_bouncing_ball_with_input]]
     </li>
     <li>
      [[Example: Composing Multiple Hybrid Subsystems (Bouncing Ball on Moving Platform)|Help_coupled_subsystems]]
     </li>
     <li>
      [[None|Help_behavior_in_C_intersection_D]]
     </li>
     <li>
      [[The Integrator System|help_integrator_system]]
     </li>
    </ul>
   </div>
   <p>
    <h4>
     Cyber-physical System (CPS) Components
    </h4>
   </p>
   <div>
    <ul>
     <li>
      [[Introduction to Cyber-physical Component Blocks|CPS_Components]]
     </li>
     <li>
      [[Continuous-time Plant|CPS_continuous_plant]]
     </li>
     <li>
      [[Zero-Order Hold (ZOH)|CPS_zero_order_hold]]
     </li>
     <li>
      [[Analog-to-Digital Converter (ADC)|CPS_analog_to_digital_converter]]
     </li>
     <li>
      [[Finite State Machine (FSM)|CPS_finite_state_machine]]
     </li>
    </ul>
   </div>
   <p>
    <h3>
     Applications of Hybrid Systems
    </h3>
   </p>
   <div>
    <ul>
     <li>
      [[Example 1:       A Vehicle Following a Path|Example_vehicle_on_path]]
     </li>
     <li>
      [[Example 2:       Synchronization of Two Fireflies|Example_fireflies]]
     </li>
     <li>
      [[Example 3:       Sample-and-hold Feedback Control|Example_zoh_feedback_control]]
     </li>
     <li>
      [[Example 4:       Estimation over a Network|Example_network_estimation]]
     </li>
    </ul>
   </div>
   <p>
    <h3>
     Other
    </h3>
   </p>
   <div>
    <ul>
     <li>
      [[Package Namespaces in the HyEQ Toolbox|MATLAB_packages]]
     </li>
     <li>
      [[Change Log|changelog]]
     </li>
     <li>
      [[Credits and Acknowledgements|acknowledgements]]
     </li>
    </ul>
   </div>
  </div>
 </body>
</html>