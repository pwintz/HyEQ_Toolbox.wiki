
<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html><head>
      <meta http-equiv="Content-Type" content="text/html; charset=utf-8">
   <!--
This HTML was auto-generated from MATLAB code.
To make changes, update the MATLAB code and republish this document.
      --><title>Hybrid Equations Toolbox Help</title><meta name="generator" content="MATLAB 9.13"><link rel="schema.DC" href="http://purl.org/dc/elements/1.1/"><meta name="DC.date" content="2022-12-02"><meta name="DC.source" content="TOC.m"><style type="text/css">
html,body,div,span,applet,object,iframe,h1,h2,h3,h4,h5,h6,p,blockquote,pre,a,abbr,acronym,address,big,cite,code,del,dfn,em,font,img,ins,kbd,q,s,samp,small,strike,strong,tt,var,b,u,i,center,dl,dt,dd,ol,ul,li,fieldset,form,label,legend,table,caption,tbody,tfoot,thead,tr,th,td{margin:0;padding:0;border:0;outline:0;font-size:100%;vertical-align:baseline;background:transparent}body{line-height:1}ol,ul{list-style:none}blockquote,q{quotes:none}blockquote:before,blockquote:after,q:before,q:after{content:'';content:none}:focus{outine:0}ins{text-decoration:none}del{text-decoration:line-through}table{border-collapse:collapse;border-spacing:0}

html { min-height:100%; margin-bottom:1px; }
html body { height:100%; margin:0px; font-family:Arial, Helvetica, sans-serif; font-size:10px; color:#000; line-height:140%; background:#fff none; overflow-y:scroll; }
html body td { vertical-align:top; text-align:left; }

h1 { padding:0px; margin:0px 0px 25px; font-family:Arial, Helvetica, sans-serif; font-size:1.5em; color:#d55000; line-height:100%; font-weight:normal; }
h2 { padding:0px; margin:0px 0px 8px; font-family:Arial, Helvetica, sans-serif; font-size:1.2em; color:#000; font-weight:bold; line-height:140%; border-bottom:1px solid #d6d4d4; display:block; }
h3 { padding:0px; margin:0px 0px 5px; font-family:Arial, Helvetica, sans-serif; font-size:1.1em; color:#000; font-weight:bold; line-height:140%; }

a { color:#005fce; text-decoration:none; }
a:hover { color:#005fce; text-decoration:underline; }
a:visited { color:#004aa0; text-decoration:none; }

p { padding:0px; margin:0px 0px 20px; }
img { padding:0px; margin:0px 0px 20px; border:none; }
p img, pre img, tt img, li img, h1 img, h2 img { margin-bottom:0px; }

ul { padding:0px; margin:0px 0px 20px 23px; list-style:square; }
ul li { padding:0px; margin:0px 0px 7px 0px; }
ul li ul { padding:5px 0px 0px; margin:0px 0px 7px 23px; }
ul li ol li { list-style:decimal; }
ol { padding:0px; margin:0px 0px 20px 0px; list-style:decimal; }
ol li { padding:0px; margin:0px 0px 7px 23px; list-style-type:decimal; }
ol li ol { padding:5px 0px 0px; margin:0px 0px 7px 0px; }
ol li ol li { list-style-type:lower-alpha; }
ol li ul { padding-top:7px; }
ol li ul li { list-style:square; }

.content { font-size:1.2em; line-height:140%; padding: 20px; }

pre, code { font-size:12px; }
tt { font-size: 1.2em; }
pre { margin:0px 0px 20px; }
pre.codeinput { padding:10px; border:1px solid #d3d3d3; background:#f7f7f7; }
pre.codeoutput { padding:10px 11px; margin:0px 0px 20px; color:#4c4c4c; }
pre.error { color:red; }

@media print { pre.codeinput, pre.codeoutput { word-wrap:break-word; width:100%; } }

span.keyword { color:#0000FF }
span.comment { color:#228B22 }
span.string { color:#A020F0 }
span.untermstring { color:#B20000 }
span.syscmd { color:#B28C00 }
span.typesection { color:#A0522D }

.footer { width:auto; padding:10px 0px; margin:25px 0px 0px; border-top:1px dotted #878787; font-size:0.8em; line-height:140%; font-style:italic; color:#878787; text-align:left; float:none; }
.footer p { margin:0px; }
.footer a { color:#878787; }
.footer a:hover { color:#878787; text-decoration:underline; }
.footer a:visited { color:#878787; }

table th { padding:7px 5px; text-align:left; vertical-align:middle; border: 1px solid #d6d4d4; font-weight:bold; }
table td { padding:7px 5px; text-align:left; vertical-align:top; border:1px solid #d6d4d4; }





  </style></head><body><div class="content"><h1>Hybrid Equations Toolbox Help</h1><!--introduction--><p>The Hybrid Equation (HyEQ) Toolbox provides methods in MATLAB and Simulink for computing and plotting numerical solutions to hybrid dynamical systems.</p><!--/introduction--><h2>Contents</h2><div><ul><li><a href="#1">Where to Start</a></li><li><a href="#2">Getting Help</a></li><li><a href="#3">Table of Contents for HyEQ Toolbox Help</a></li></ul></div><h2 id="1">Where to Start</h2><p>Depending on your prior experience one of the following pages would be a good place to start learning how to use the HyEQ Toolbox.</p><div><ul><li>If you are unfamliar with hybrid systems, read <a href="matlab:hybrid.internal.openHelp('intro_to_hybrid_systems')">Introduction to Hybrid Systems</a> for a brief introduction to the mathematical modeling of hybrid systems.</li><li>For users of HyEQ Toolbox version 2.40 (and earlier versions), see <a href="matlab:hybrid.internal.openHelp('ConvertingLegacyCodeToVersion3_demo')">the guide to quickly converting old code to use new features</a>.</li><li>All others should start with the documentation for the <a href="matlab:hybrid.internal.openHelp('TOC_matlab')">HyEQ MATLAB library</a> or the <a href="matlab:hybrid.internal.openHelp('TOC_simulink')">HyEQ Simulink library</a>.</li></ul></div><p>A full list of HyEQ Toolbox help pages is given below.</p><h2 id="2">Getting Help</h2><p>To learn more about a particular component of the toolbox, execute <tt>help [name]</tt> or <tt>doc [name]</tt> in the MATLAB command window, where <tt>[name]</tt> is the name of a class, function, or package (<tt>help</tt> prints a short description and <tt>doc</tt> opens the documentation page). For example, to learn about <tt>HybridSystem</tt>, run</p><pre class="language-matlab">help <span class="string">HybridSystem</span>
</pre><p>or</p><pre class="language-matlab">doc <span class="string">HybridSystem</span>
</pre><p>To report a problem, request a feature, or ask for help, <a href="https://github.com/pnanez/HyEQ_Toolbox/issues/new">submit an issue</a> on our GitHub repository.</p><h2 id="3">Table of Contents for HyEQ Toolbox Help</h2><p>A list of help topics is given below.</p><div><ul><li><a href="matlab:hybrid.internal.openHelp('intro_to_hybrid_systems')">Introduction to Hybrid Systems</a></li></ul></div><p><h3>The Hybrid Equations MATLAB Library</h3></p><p>The following pages contain introductory guides for how to use the MATLAB-based portion of the Hybrid Equations Toolbox.</p><div><ul><li><a href="matlab:hybrid.internal.openHelp('HybridSystem_demo')">Creating and Simulating Hybrid Systems</a></li><li><a href="matlab:hybrid.internal.openHelp('HybridPlotBuilder_demo')">Plotting Hybrid Arcs</a></li><li><a href="matlab:hybrid.internal.openHelp('CompositeHybridSystem_demo')">Creating and Simulating Composite Hybrid Subsystems</a></li><li><a href="matlab:hybrid.internal.openHelp('ConvertingLegacyCodeToVersion3_demo')">Updating Code Designed for HyEQ Toolbox v2.04 to Use v3.0 Features.</a></li><li><a href="matlab:hybrid.internal.openHelp('MATLAB_ZOH_example_demo')">Example: Composite Hybrid System with Zero-order Hold Subsystem.</a></li><li><a href="matlab:hybrid.internal.openHelp('MATLAB_switched_system_example_demo')">Example: Composite Hybrid System with Switched Subsystem.</a></li></ul></div><p><h3>The Hybrid Equations Simulink Library</h3></p><p>The following pages describe how to use the Simulink-based portion of the Hybrid Equations Toolbox.</p><div><ul><li><a href="matlab:hybrid.internal.openHelp('Help_SimulinkLibrary')">Introduction to HyEQ Simulink library.</a></li><li><a href="matlab:hybrid.internal.openHelp('Help_bouncing_ball')">Example: Hybrid System with External Functions (Bouncing Ball)</a></li><li><a href="matlab:hybrid.internal.openHelp('Help_bouncing_ball_with_input')">Example: Hybrid System with Embedded Functions (Bouncing Ball with Input)</a></li><li><a href="matlab:hybrid.internal.openHelp('Help_coupled_subsystems')">Example: Composing Multiple Hybrid Subsystems (Bouncing Ball on Moving Platform)</a></li><li><a href="matlab:hybrid.internal.openHelp('Help_behavior_in_C_intersection_D')">Defining Behavior in the Intersection of <tt>C</tt> and <tt>D</tt></a></li><li><a href="matlab:hybrid.internal.openHelp('help_integrator_system')">The Integrator System</a></li></ul></div><p><h4>Cyber-physical System (CPS) Components</h4></p><div><ul><li><a href="matlab:hybrid.internal.openHelp('CPS_Components')">Introduction to Cyber-physical Component Blocks</a></li><li><a href="matlab:hybrid.internal.openHelp('CPS_continuous_plant')">Continuous-time Plant</a></li><li><a href="matlab:hybrid.internal.openHelp('CPS_zero_order_hold')">Zero-Order Hold (ZOH)</a></li><li><a href="matlab:hybrid.internal.openHelp('CPS_analog_to_digital_converter')">Analog-to-Digital Converter (ADC)</a></li><li><a href="matlab:hybrid.internal.openHelp('CPS_finite_state_machine')">Finite State Machine (FSM)</a></li></ul></div><p><h3>Applications of Hybrid Systems</h3></p><div><ul><li><a href="matlab:hybrid.internal.openHelp('Example_vehicle_on_path')">Example 1:       A Vehicle Following a Path</a></li><li><a href="matlab:hybrid.internal.openHelp('Example_fireflies')">Example 2:       Synchronization of Two Fireflies</a></li><li><a href="matlab:hybrid.internal.openHelp('Example_zoh_feedback_control.html')">Example 3:       Sample-and-hold Feedback Control</a></li><li><a href="matlab:hybrid.internal.openHelp('Example_network_estimation')">Example 4:       Estimation over a Network</a></li></ul></div><p><h3>Other</h3></p><div><ul><li><a href="matlab:hybrid.internal.openHelp('MATLAB_packages')">Package Namespaces in the HyEQ Toolbox</a></li><li><a href="matlab:hybrid.internal.openHelp('changelog')">Change Log</a></li><li><a href="matlab:hybrid.internal.openHelp('acknowledgements')">Credits and Acknowledgements</a></li></ul></div><p class="footer"><br><a href="https://www.mathworks.com/products/matlab/">Published with MATLAB&reg; R2022b</a><br></p></div><!--
##### SOURCE BEGIN #####
%% Hybrid Equations Toolbox Help
% The Hybrid Equation (HyEQ) Toolbox provides methods in MATLAB and Simulink 
% for computing and plotting numerical solutions to hybrid dynamical systems. 
% 
%% Where to Start
% Depending on your prior experience one of the following pages would be a good
% place to start learning how to use the HyEQ Toolbox.
% 
% * If you are unfamliar with hybrid systems, read
% <matlab:hybrid.internal.openHelp('intro_to_hybrid_systems') 
%   Introduction to Hybrid Systems> 
% for a brief introduction to the mathematical modeling of hybrid systems. 
% * For users of HyEQ Toolbox version 2.40 (and earlier versions), see
% <matlab:hybrid.internal.openHelp('ConvertingLegacyCodeToVersion3_demo') 
%   the guide to quickly converting old code to use new features>.
% * All others should start with the documentation for the  
% <matlab:hybrid.internal.openHelp('TOC_matlab') HyEQ MATLAB library>
% or the <matlab:hybrid.internal.openHelp('TOC_simulink') HyEQ Simulink
% library>.
% 
% A full list of HyEQ Toolbox help pages is given below.

%% Getting Help
% To learn more about a particular component of the toolbox, execute  
% |help [name]| 
% or 
% |doc [name]| 
% in the MATLAB command window, 
% where |[name]| is the name 
% of a class, function, or package
% (|help| prints a short description and |doc| opens the documentation page).
% For example, to learn about |HybridSystem|, run 
% 
%   help HybridSystem
% 
% or 
% 
%   doc HybridSystem
% 
% To report a problem, request a feature, or ask for help, <https://github.com/pnanez/HyEQ_Toolbox/issues/new 
% submit an issue> on our GitHub repository.
% 
%% Table of Contents for HyEQ Toolbox Help
% A list of help topics is given below.
% 
% * <matlab:hybrid.internal.openHelp('intro_to_hybrid_systems') Introduction to Hybrid Systems>
% 
% <html><h3>The Hybrid Equations MATLAB Library</h3></html>
% 
% The following pages contain introductory guides for how to use the
% MATLAB-based portion of the Hybrid Equations Toolbox.
% 
% * <matlab:hybrid.internal.openHelp('HybridSystem_demo') 
%       Creating and Simulating Hybrid Systems> 
% * <matlab:hybrid.internal.openHelp('HybridPlotBuilder_demo') 
%       Plotting Hybrid Arcs> 
% * <matlab:hybrid.internal.openHelp('CompositeHybridSystem_demo') 
%       Creating and Simulating Composite Hybrid Subsystems> 
% * <matlab:hybrid.internal.openHelp('ConvertingLegacyCodeToVersion3_demo') 
%       Updating Code Designed for HyEQ Toolbox v2.04 to Use v3.0 Features.> 
% * <matlab:hybrid.internal.openHelp('MATLAB_ZOH_example_demo') 
%       Example: Composite Hybrid System with Zero-order Hold Subsystem.> 
% * <matlab:hybrid.internal.openHelp('MATLAB_switched_system_example_demo') 
%       Example: Composite Hybrid System with Switched Subsystem.> 
% 
% <html><h3>The Hybrid Equations Simulink Library</h3></html>
% 
% The following pages describe how to use the
% Simulink-based portion of the Hybrid Equations Toolbox.
% 
% * <matlab:hybrid.internal.openHelp('Help_SimulinkLibrary') 
%       Introduction to HyEQ Simulink library.>
% * <matlab:hybrid.internal.openHelp('Help_bouncing_ball')
%       Example: Hybrid System with External Functions (Bouncing Ball)>
% * <matlab:hybrid.internal.openHelp('Help_bouncing_ball_with_input')
%       Example: Hybrid System with Embedded Functions (Bouncing Ball with Input)>
% * <matlab:hybrid.internal.openHelp('Help_coupled_subsystems') 
%       Example: Composing Multiple Hybrid Subsystems (Bouncing Ball on Moving Platform)>
% * <matlab:hybrid.internal.openHelp('Help_behavior_in_C_intersection_D')
%       Defining Behavior in the Intersection of |C| and |D|>
% * <matlab:hybrid.internal.openHelp('help_integrator_system') 
%       The Integrator System>
% 
% <html><h4>Cyber-physical System (CPS) Components</h4></html>
% 
% * <matlab:hybrid.internal.openHelp('CPS_Components') 
%       Introduction to Cyber-physical Component Blocks> 
% * <matlab:hybrid.internal.openHelp('CPS_continuous_plant') 
%       Continuous-time Plant>
% * <matlab:hybrid.internal.openHelp('CPS_zero_order_hold')
%        Zero-Order Hold (ZOH)>
% * <matlab:hybrid.internal.openHelp('CPS_analog_to_digital_converter') 
%       Analog-to-Digital Converter (ADC)>
% * <matlab:hybrid.internal.openHelp('CPS_finite_state_machine')
%       Finite State Machine (FSM)>
% 
% <html><h3>Applications of Hybrid Systems</h3></html>
% 
% * <matlab:hybrid.internal.openHelp('Example_vehicle_on_path') Example 1: 
%       A Vehicle Following a Path>
% * <matlab:hybrid.internal.openHelp('Example_fireflies') Example 2: 
%       Synchronization of Two Fireflies>
% * <matlab:hybrid.internal.openHelp('Example_zoh_feedback_control.html') Example 3: 
%       Sample-and-hold Feedback Control>
% * <matlab:hybrid.internal.openHelp('Example_network_estimation') Example 4: 
%       Estimation over a Network>
% 
% <html><h3>Other</h3></html>
% 
% * <matlab:hybrid.internal.openHelp('MATLAB_packages') Package Namespaces in the HyEQ Toolbox>
% * <matlab:hybrid.internal.openHelp('changelog') Change Log>
% * <matlab:hybrid.internal.openHelp('acknowledgements') Credits and Acknowledgements>


% DEVELOPEMENT NOTES (leave an empty line before this section so that it is
% excluded from published HTML):
% The contents of TOC.m serve as the master copy of the table of
% contents for the HyEQ Toolbox help subsections. 
% The subsections of this file should be
% copied to TOC_matlab.m, TOC_simulink.m, TOC_cps.m, and TOC_examples.m
% when the relevant portion is changed. 
% 
% Note that the section headings of this file are coded using <html> and <h3>
% tags instead of starting the line with "%%". This is to prevent a unwanted
% table of contents to be added at the top of this file. When copying
% subsections to their respective files, the <html><h3> tags must be replaced by
% "%%" to mark the line as the page title.

##### SOURCE END #####
--></body></html>