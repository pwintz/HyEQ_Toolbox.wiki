<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Example: Composite Hybrid System with Switched Subsystem
   </h1>
   <p>
    We create a composite system that consists of a plant, two controllers, and a switch that toggles between the controllers based on some criteria.
   </p>
   <pre class="codeinput">A = [0, 1; 0, 0];
B = [0; 1];
K0 = [-1, -1];
K1 = [ 2, -1];
input_dim = 1;
plant = hybrid.subsystems.LinearContinuousSubsystem(A, B);
controller_0 = hybrid.subsystems.MemorylessSubsystem(2, 1, @(~, z_plant) K0*z_plant);
controller_1 = hybrid.subsystems.MemorylessSubsystem(2, 1, @(~, z_plant) K1*z_plant);
switcher = hybrid.subsystems.SwitchSubsystem(input_dim);
sys = CompositeHybridSystem(<span class="string">'plant'</span>, plant, <span class="keyword">...</span>
                             <span class="string">'kappa0'</span>, controller_0, <span class="keyword">...</span>
                             <span class="string">'kappa1'</span>, controller_1, <span class="keyword">...</span>
                             <span class="string">'switcher'</span>, switcher)
</pre>
   <pre class="codeoutput">sys = 
CompositeHybridSystem:
├ Subsystem 1: 'plant' (hybrid.subsystems.LinearContinuousSubsystem)
│ 		  Flow input: @(~,~,~,~,~)zeros(1,1)
│ 		  Jump input: @(~,~,~,~,~)zeros(1,1)
│ 		      Output: y1=@(x)C*x
│ 		 Dimensions: State=2, Input=1, Output=2
├ Subsystem 2: 'kappa0' (hybrid.subsystems.MemorylessSubsystem)
│ 		  Flow input: @(~,~,~,~,~)zeros(2,1)
│ 		  Jump input: @(~,~,~,~,~)zeros(2,1)
│ 		      Output: y2=@(~,z_plant)K0*z_plant
│ 		 Dimensions: State=0, Input=2, Output=1
├ Subsystem 3: 'kappa1' (hybrid.subsystems.MemorylessSubsystem)
│ 		  Flow input: @(~,~,~,~,~)zeros(2,1)
│ 		  Jump input: @(~,~,~,~,~)zeros(2,1)
│ 		      Output: y3=@(~,z_plant)K1*z_plant
│ 		 Dimensions: State=0, Input=2, Output=1
└ Subsystem 4: 'switcher' (hybrid.subsystems.SwitchSubsystem)
  		  Flow input: @(~,~,~,~,~)zeros(4,1)
  		  Jump input: @(~,~,~,~,~)zeros(4,1)
  		      Output: y4=@(q,u)output_switch(q,u)
  		 Dimensions: State=1, Input=4, Output=1
</pre>
   <p>
    The full state vector is passed as input to the controllers. We can ommit the '~'s from the argument list since we only use the first argument is used.
   </p>
   <pre class="codeinput">sys.setInput(controller_0, @(z_plant, ~, ~, ~) z_plant);  <span class="comment">% '~'s included</span>
sys.setInput(controller_1, @(z_plant) z_plant); <span class="comment">% '~'s omitted</span>
</pre>
   <p>
    The current choice of controller is stored as state variable
    <tt>
     q
    </tt>
    in
    <tt>
     switcher
    </tt>
    , where
    <tt>
     controller_0
    </tt>
    is passed through as the output of
    <tt>
     switcher
    </tt>
    whenever
    <tt>
     q = 0
    </tt>
    and
    <tt>
     controller_1
    </tt>
    is passed through when
    <tt>
     q = 1
    </tt>
    . The plant state
    <tt>
     z_plant
    </tt>
    and output of the controllers, named
    <tt>
     u0
    </tt>
    and
    <tt>
     u1
    </tt>
    , are passed to the switcher. The
    <tt>
     SwitchSubsystem
    </tt>
    class provides a
    <tt>
     wrapInput
    </tt>
    method that handles the creation of the input vector from the given values. The third argument to
    <tt>
     wrapInput
    </tt>
    is the criteria for switching to to
    <tt>
     q = 0
    </tt>
    and the fourth argument is the criteria for switching to
    <tt>
     q = 1
    </tt>
    . If #
    <tt>
     q=0
    </tt>
    and the third argument of
    <tt>
     wrapInput
    </tt>
    is zero, #
    <tt>
     q=1
    </tt>
    and fourth argument of
    <tt>
     wrapInput
    </tt>
    is zero, or # the third and fourth arguments of
    <tt>
     wrapInput
    </tt>
    are zero, then
    <tt>
     q
    </tt>
    is held constant.
   </p>
   <pre class="codeinput">sys.setInput(switcher, @(z_plant, u0, u1) <span class="keyword">...</span>
             switcher.wrapInput(u0, u1, norm(z_plant) &gt;= 3, norm(z_plant) &lt;= 1));
</pre>
   <p>
    The output of the switch is passed to the plant.
   </p>
   <pre class="codeinput">sys.setInput(plant, @(~, ~, ~, u_switched) u_switched);
</pre>
   <p>
    Compute a solution. Note that the MemorylessSubsystems have no state, so empty arrays are given in
    <tt>
     x0
    </tt>
    for the corresponding subsystems.
   </p>
   <pre class="codeinput">x0 = {[10; 0], [], [], 1};
sol = sys.solve(x0, [0, 100], [0, 100])
</pre>
   <pre class="codeoutput">sol = 
  CompositeHybridSolution with properties:

            subsys_count: 4
                      x0: [7×1 double]
                      xf: [7×1 double]
       termination_cause: T_REACHED_END_OF_TSPAN
                       t: [1023×1 double]
                       j: [1023×1 double]
                       x: [1023×7 double]
            flow_lengths: [39×1 double]
              jump_times: [38×1 double]
    shortest_flow_length: 0
       total_flow_length: 100
              jump_count: 38
</pre>
   <p>
    Plot the solution, using different colors when
    <img alt="$q=0$" src="MATLAB_switched_system_example_demo_eq09610674233303638666.png" style="width:33px;height:14px;"/>
    and
    <img alt="$q=1$" src="MATLAB_switched_system_example_demo_eq12657942344642214691.png" style="width:33px;height:14px;"/>
    .
   </p>
   <pre class="codeinput">clf
hold <span class="string">on</span>
q = sol(<span class="string">'switcher'</span>).x;
hpb = HybridPlotBuilder().jumpMarker(<span class="string">'none'</span>);

<span class="comment">% Plot solution where q=0</span>
hpb.filter(q == 0)<span class="keyword">...</span>
    .legend(<span class="string">'$q = 0$'</span>)<span class="keyword">...</span>
    .plotPhase(sol(<span class="string">'plant'</span>));

<span class="comment">% Plot solution where q=1</span>
hpb.filter(q == 1)<span class="keyword">...</span>
    .legend(<span class="string">'$q = 1$'</span>)<span class="keyword">...</span>
    .flowColor(<span class="string">'green'</span>)<span class="keyword">...</span>
    .plotPhase(sol(<span class="string">'plant'</span>));

<span class="comment">% Configure plot appearance</span>
axis <span class="string">equal</span>
axis <span class="string">padded</span>
set(gca(), <span class="string">'XAxisLocation'</span>, <span class="string">'origin'</span>);
set(gca(), <span class="string">'YAxisLocation'</span>, <span class="string">'origin'</span>);
</pre>
   <img alt="" hspace="5" src="MATLAB_switched_system_example_demo_01.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Example: Composite Hybrid System with Switched Subsystem
% We create a composite system that consists of a plant, two controllers, and a
% switch that toggles between the controllers based on some criteria. 
A = [0, 1; 0, 0];
B = [0; 1];
K0 = [-1, -1];
K1 = [ 2, -1];
input_dim = 1;
plant = hybrid.subsystems.LinearContinuousSubsystem(A, B);
controller_0 = hybrid.subsystems.MemorylessSubsystem(2, 1, @(~, z_plant) K0*z_plant);
controller_1 = hybrid.subsystems.MemorylessSubsystem(2, 1, @(~, z_plant) K1*z_plant);
switcher = hybrid.subsystems.SwitchSubsystem(input_dim);
sys = CompositeHybridSystem('plant', plant, ...
                             'kappa0', controller_0, ...
                             'kappa1', controller_1, ...
                             'switcher', switcher)

%% 
% The full state vector is passed as input to the controllers. We can ommit the
% '~'s from the argument list since we only use the first argument is used. 
sys.setInput(controller_0, @(z_plant, ~, ~, ~) z_plant);  % '~'s included 
sys.setInput(controller_1, @(z_plant) z_plant); % '~'s omitted

%%
% The current choice of controller is stored as state variable |q|
% in |switcher|, where |controller_0| is passed through as the output of
% |switcher| whenever |q = 0| and |controller_1| is passed through when |q = 1|.
% The plant state |z_plant| and output of the controllers, named |u0| and |u1|,
% are passed to the switcher. The |SwitchSubsystem| class provides a |wrapInput|
% method that handles the creation of the input vector from the given values. 
% The third argument to |wrapInput| is the criteria for switching to 
% to |q = 0| and the fourth argument is the criteria for switching to
% |q = 1|. If 
% # |q=0| and the third argument of |wrapInput| is zero, 
% # |q=1| and fourth argument of |wrapInput| is zero, or 
% # the third and fourth arguments of |wrapInput| are zero, 
% then |q| is held constant.
sys.setInput(switcher, @(z_plant, u0, u1) ...
             switcher.wrapInput(u0, u1, norm(z_plant) >= 3, norm(z_plant) <= 1));
                    
%% 
% The output of the switch is passed to the plant.
sys.setInput(plant, @(~, ~, ~, u_switched) u_switched);

%%
% Compute a solution. Note that the MemorylessSubsystems have no state, so empty
% arrays are given in |x0| for the corresponding subsystems.
x0 = {[10; 0], [], [], 1};
sol = sys.solve(x0, [0, 100], [0, 100])

%% 
% Plot the solution, using different colors when $q=0$ and $q=1$.
clf  
hold on
q = sol('switcher').x;
hpb = HybridPlotBuilder().jumpMarker('none');

% Plot solution where q=0 
hpb.filter(q == 0)...
    .legend('$q = 0$')...
    .plotPhase(sol('plant'));

% Plot solution where q=1
hpb.filter(q == 1)...
    .legend('$q = 1$')...
    .flowColor('green')...
    .plotPhase(sol('plant'));

% Configure plot appearance
axis equal
axis padded
set(gca(), 'XAxisLocation', 'origin'); 
set(gca(), 'YAxisLocation', 'origin');
##### SOURCE END #####
-->
 </body>
</html>