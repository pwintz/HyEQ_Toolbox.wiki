<!DOCTYPE html
  PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
 <body>
  <div class="content">
   <h1>
    Plotting Hybrid Arcs
   </h1>
   <!--introduction-->
   <p>
    In this document, we describe how to generate plots of
    <tt>
     HybridArc
    </tt>
    objects using
    <tt>
     HybridPlotBuilder
    </tt>
    .
   </p>
   <!--/introduction-->
   <h2>
    Contents
   </h2>
   <div>
    <ul>
     <li>
      <a href="#1">
       Setup
      </a>
     </li>
     <li>
      <a href="#2">
       Basic Plotting
      </a>
     </li>
     <li>
      <a href="#11">
       Automatic Subplots
      </a>
     </li>
     <li>
      <a href="#14">
       Choosing Components to Plot
      </a>
     </li>
     <li>
      <a href="#16">
       Plotting Other Values
      </a>
     </li>
     <li>
      <a href="#19">
       Customizing Plot Appearance
      </a>
     </li>
     <li>
      <a href="#25">
       Titles, Labels, and Legends
      </a>
     </li>
     <li>
      <a href="#44">
       Filtering Solutions
      </a>
     </li>
     <li>
      <a href="#47">
       Replacing vs. Adding Plots to a Figure
      </a>
     </li>
     <li>
      <a href="#49">
       Modifying Defaults
      </a>
     </li>
     <li>
      <a href="#53">
       Additional Configuration
      </a>
     </li>
    </ul>
   </div>
   <h2 id="1">
    Setup
   </h2>
   <p>
    First, we create several
    <tt>
     HybridArc
    </tt>
    solution objects to use as examples
   </p>
   <pre class="codeinput">import <span class="string">hybrid.examples.*</span>
config = HybridSolverConfig(<span class="string">'Refine'</span>, 15); <span class="comment">% 'Refine' option makes the plots smoother.</span>
system = BouncingBall();
system_3D = Example3DHybridSystem();
sol    = system.solve([10, 0], [0 30], [0 30], config);
sol_3D = system_3D.solve([0; 1; 0], [0, 20], [0, 100], config);
sol_8D = HybridArc(sol.t, sol.j, sol.x(:, 1)*(1:8));
</pre>
   <h2 id="2">
    Basic Plotting
   </h2>
   <p>
    The Hybrid Equations Toolbox provides two approaches to plotting hybrid solutions, depending the level of control required. The first approach, designed for quickly viewing solutions, is to pass a
    <tt>
     HybridArc
    </tt>
    object to
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    ,
    <tt>
     plotHybrid
    </tt>
    , or
    <tt>
     plotPhase
    </tt>
    . The
    <tt>
     plotFlows
    </tt>
    function plots each component of the solution versus discrete time
    <img alt="$t$" src="HybridPlotBuilder_demo_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    .
   </p>
   <pre class="codeinput">plotFlows(sol); <span class="comment">% x vs. t</span>
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_01.png" vspace="5"/>
   <p>
    The
    <tt>
     plotJumps
    </tt>
    function plots each component of the solution versus discrete time
    <img alt="$j$" src="HybridPlotBuilder_demo_eq06791872479074567463.png" style="width:6px;height:14px;"/>
    .
   </p>
   <pre class="codeinput">plotJumps(sol); <span class="comment">% x vs. j</span>
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_02.png" vspace="5"/>
   <p>
    The
    <tt>
     plotHybrid
    </tt>
    function plots each component of the solution versus hybrid time
    <img alt="$(t, j)$" src="HybridPlotBuilder_demo_eq02322525278786182439.png" style="width:28px;height:15px;"/>
    .
   </p>
   <pre class="codeinput">plotHybrid(sol); <span class="comment">% x vs. (t, j)</span>
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_03.png" vspace="5"/>
   <p>
    The
    <tt>
     plotPhase
    </tt>
    function plots a 2D or 3D solution vector
    <tt>
     x
    </tt>
    in phase space.
   </p>
   <pre class="codeinput">plotPhase(sol); <span class="comment">% x1 vs. x2</span>
title(<span class="string">'2D Phase Plot'</span>)
snapnow; clf
plotPhase(sol_3D)
title(<span class="string">'3D Phase Plot'</span>)
view([63.6 28.2]) <span class="comment">% Adjust the view angle.</span>
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_04.png" vspace="5"/>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_05.png" vspace="5"/>
   <p>
    For solutions with four or less components,
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    ,
    <tt>
     plotHybrid
    </tt>
    plot each component in separate subplots, as shown above. Solutions with five or more components are plotted in a single subplot with each colors and a legend included to label each component.
   </p>
   <pre class="codeinput">plotFlows(sol_8D)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_06.png" vspace="5"/>
   <p>
    The second plotting approach is to use the
    <tt>
     HybridPlotBuilder
    </tt>
    class explicitly (the first approach also uses
    <tt>
     HybridPlotBuilder
    </tt>
    "under the hood" to draw plots). This approach allows for extensive customization and is therefore, better suited for creation of plots for publication. The remainder of this document discusses how to use the second approach. The first step is to create an instance of
    <tt>
     HybridPlotBuilder
    </tt>
    .
   </p>
   <pre class="codeinput">hpb = HybridPlotBuilder();
</pre>
   <p>
    Properties are set by calling functions (described below) on the
    <tt>
     HybridPlotBuilder
    </tt>
    object.
   </p>
   <pre class="codeinput">hpb.flowColor(<span class="string">'black'</span>); <span class="comment">% Set the flow color to black.</span>
</pre>
   <p>
    To create a plot, one of the plotting functions
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    ,
    <tt>
     plotHybrid
    </tt>
    , or
    <tt>
     plotPhase
    </tt>
    is called. Note that subplots are not created, by default.
   </p>
   <pre class="codeinput">hpb.plotFlows(sol)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_07.png" vspace="5"/>
   <p>
    In MATLAB R2016a and later, if the plot builder is only used once, it can be used immediately without assigning it to a variable by
    <i>
     chaining
    </i>
    a series of function calls.
   </p>
   <pre class="language-matlab">HybridPlotBuilder().flowColor(<span class="string">'black'</span>).plotFlows(sol);
</pre>
   <p>
    Prior to MATLAB R2016a, function calls cannot be chained directly after a constructor, so the code above must be split into a variable assignment, followed by the function calls:
   </p>
   <pre class="language-matlab">hpb = HybridPlotBuilder();
hpb.flowColor(<span class="string">'black'</span>).plotFlows(sol);
</pre>
   <h2 id="11">
    Automatic Subplots
   </h2>
   <p>
    Automatic subplots can be enabled by calling
    <tt>
     HybridPlotBuilder.subplots('on')
    </tt>
    . When auto-subplots is
    <tt>
     'on'
    </tt>
    and
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    , or
    <tt>
     plotHybrid
    </tt>
    is called, then a subplot is created for each plotted state component. If, on the otherhand,
    <tt>
     plotPhase
    </tt>
    is called, then a single subplot is created. If the current figure did not, previously, have the correct number of subplots, then the figure is cleared before plotting.
   </p>
   <pre class="codeinput">HybridPlotBuilder().subplots(<span class="string">'on'</span>).plotFlows(sol)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_08.png" vspace="5"/>
   <p>
    When auto-subplots is
    <tt>
     'off'
    </tt>
    , all plots are placed in the current axes (the default value is
    <tt>
     'off'
    </tt>
    ).
   </p>
   <pre class="codeinput">clf <span class="comment">% clear figure. Otherwise previous subplots are reused.</span>
subplot(2, 1, 1)
HybridPlotBuilder().subplots(<span class="string">'off'</span>).plotFlows(sol_8D)
subplot(2, 1, 2)
HybridPlotBuilder().subplots(<span class="string">'off'</span>).plotPhase(sol)
axis <span class="string">padded</span>
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_09.png" vspace="5"/>
   <p>
    At this point, if we call a plotting function with auto-subplots
    <tt>
     'on'
    </tt>
    , then the figure is reset to the correct number of subplots.
   </p>
   <pre class="codeinput"><span class="comment">%    &lt;- No 'clf' here.</span>
HybridPlotBuilder().subplots(<span class="string">'on'</span>).plotPhase(sol)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_10.png" vspace="5"/>
   <h2 id="14">
    Choosing Components to Plot
   </h2>
   <p>
    Often, you may wish to plot only some of the components in a
    <tt>
     HybridArc
    </tt>
    object
    <tt>
     hybrid_arc
    </tt>
    . To select particular components of
    <tt>
     hybrid_arc
    </tt>
    , call
    <a href="matlab:doc('HybridArc.select')">
     <tt>
      hybrid_arc.select(ndxs)
     </tt>
    </a>
    where
    <tt>
     ndxs
    </tt>
    is a vector containing the indices of the components you wish to plot. Then, simply pass the output to one of the plotting functions. For example, to plot components 1 and 2, pass the array
    <tt>
     [1, 2]
    </tt>
    or (equivalently)
    <tt>
     1:2
    </tt>
    to
    <tt>
     select
    </tt>
    .
   </p>
   <pre class="codeinput">clf
plotPhase(sol_3D.select([1,2]));
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_11.png" vspace="5"/>
   <p>
    To switch the order of components in the plot, simply switch the order in the array. Note that the labels
    <img alt="$x_1$" src="HybridPlotBuilder_demo_eq15101748249292083964.png" style="width:13px;height:9px;"/>
    and
    <img alt="$x_2$" src="HybridPlotBuilder_demo_eq06755002702476203006.png" style="width:13px;height:9px;"/>
    do not update to reflect the switched order.
   </p>
   <pre class="codeinput">HybridPlotBuilder().plotPhase(sol_3D.select([2,1]));
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_12.png" vspace="5"/>
   <h2 id="16">
    Plotting Other Values
   </h2>
   <p>
    It is possible to plot values contained in an array while using the hybrid time domain from a given
    <tt>
     HybridArc
    </tt>
    . To accomplish this, pass a
    <tt>
     HybridArc
    </tt>
    object as the first argument to a plotting function and pass the array of values as the second argument. The number of rows in the values array must match the number of entries in
    <tt>
     sol.t
    </tt>
    .
   </p>
   <pre class="codeinput">clf
height = sol.x(:, 1); <span class="comment">% Extract height component</span>
HybridPlotBuilder().plotFlows(sol, -height) <span class="comment">% Plot negative height</span>
title(<span class="string">'Negative Height'</span>)
ylabel(<span class="string">'$x_1$'</span>)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_13.png" vspace="5"/>
   <p>
    Alternatively, a function handle can be evaluated and plotted at each time step in a
    <tt>
     HybridArc
    </tt>
    . The evaluation of the function is done via
    <a href="matlab:doc('HybridArc.evaluateFunction')">
     <tt>
      HybridArc.evaluateFunction()
     </tt>
    </a>
    .
   </p>
   <pre class="codeinput">g = system.gamma; <span class="comment">% gravity</span>
HybridPlotBuilder().plotFlows(sol, @(x) g*x(1) + 0.5*x(2)^2);
title(<span class="string">'Total Energy'</span>)
ylabel(<span class="string">'$E$'</span>)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_14.png" vspace="5"/>
   <p>
    The function handle passed to plotting function must have the input arguments
    <tt>
     @(x)
    </tt>
    ,
    <tt>
     @(x, t)
    </tt>
    or
    <tt>
     @(x, t, j)
    </tt>
    and return a column vector.
   </p>
   <h2 id="19">
    Customizing Plot Appearance
   </h2>
   <p>
    The following functions modify the appearance of flows.
   </p>
   <pre class="codeinput">HybridPlotBuilder()<span class="keyword">...</span>
    .flowColor(<span class="string">'black'</span>)<span class="keyword">...</span>
    .flowLineWidth(2)<span class="keyword">...</span>
    .flowLineStyle(<span class="string">':'</span>)<span class="keyword">...</span>
    .plotFlows(sol.select(1))
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_15.png" vspace="5"/>
   <p>
    Similarly, we can change the appearance of jumps.
   </p>
   <pre class="codeinput">HybridPlotBuilder()<span class="keyword">...</span>
    .jumpColor(<span class="string">'m'</span>)<span class="keyword">...</span><span class="comment"> % magenta</span>
    .jumpLineWidth(1)<span class="keyword">...</span>
    .jumpLineStyle(<span class="string">'-.'</span>)<span class="keyword">...</span>
    .jumpStartMarker(<span class="string">'+'</span>)<span class="keyword">...</span>
    .jumpStartMarkerSize(16)<span class="keyword">...</span>
    .jumpEndMarker(<span class="string">'o'</span>)<span class="keyword">...</span>
    .jumpEndMarkerSize(10)<span class="keyword">...</span>
    .plotPhase(sol_3D.select(1:2))
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_16.png" vspace="5"/>
   <p>
    To configure the the jump markers on
    <i>
     both
    </i>
    sides of jumps with a single function call, omit 'Start' and 'End' from the function names:
   </p>
   <pre class="codeinput">HybridPlotBuilder()<span class="keyword">...</span>
    .jumpMarker(<span class="string">'s'</span>)<span class="keyword">...</span><span class="comment"> % square</span>
    .jumpMarkerSize(12)<span class="keyword">...</span>
    .plotPhase(sol_3D.select(1:2))
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_17.png" vspace="5"/>
   <p>
    To hide jumps or flows, set the corresponding color to
    <tt>
     'none'
    </tt>
    . To hide jump markers only, but show jump lines set the marker style to
    <tt>
     'none'
    </tt>
    . Similarly, to hide only jump lines, set the jump line style to
    <tt>
     'none'
    </tt>
    .
   </p>
   <pre class="codeinput">HybridPlotBuilder()<span class="keyword">...</span>
    .flowColor(<span class="string">'none'</span>)<span class="keyword">...</span>
    .jumpEndMarker(<span class="string">'none'</span>)<span class="keyword">...</span>
    .jumpLineStyle(<span class="string">'none'</span>)<span class="keyword">...</span>
    .plotFlows(sol.select(2))
title(<span class="string">'Start of Each Jump'</span>) <span class="comment">% An alternative way to add titles is shown below.</span>
ylabel(<span class="string">'$x_2$'</span>)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_18.png" vspace="5"/>
   <p>
    Sequences of colors can be set by passing a cell array to the color functions. When auto-subplots are off, the color that each component is plotted rotates through the given colors. The following commands create a plot where the first component is plotted with blue flows and red jumps, and the second component is plotted with black flows and green jumps. (If the solution had a third component, the colors would cycle back to blue flows and red jumps.)
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().subplots(<span class="string">'off'</span>)<span class="keyword">...</span>
    .flowColor({<span class="string">'blue'</span>, <span class="string">'black'</span>})<span class="keyword">...</span>
    .jumpColor({<span class="string">'red'</span>, <span class="string">'green'</span>})<span class="keyword">...</span>
    .legend(<span class="string">'Component 1'</span>, <span class="string">'Component 2'</span>)<span class="keyword">...</span><span class="comment"> % The 'legend' function is described below.</span>
    .plotFlows(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_19.png" vspace="5"/>
   <p>
    When auto-subplots are enabled, then all the plots added by a single call to a plotting function are the same color, and all the plots added by the next call to a plotting function are the next color, and so on. Note, here, we set both flow and jump color via the
    <tt>
     color
    </tt>
    function. Furthermore, the
    <tt>
     'matlab'
    </tt>
    argument tells
    <tt>
     HybridPlotBuilder
    </tt>
    to use the default colors used by MATLAB plots.
   </p>
   <pre class="codeinput">hpb = HybridPlotBuilder().subplots(<span class="string">'on'</span>).color(<span class="string">'matlab'</span>);
hold <span class="string">on</span>
hpb.legend(<span class="string">'$h$'</span>, <span class="string">'$v$'</span>).plotFlows(sol);
hpb.legend(<span class="string">'$2h$'</span>, <span class="string">'$2v$'</span>).plotFlows(sol, @(x) 2*x);
hpb.legend(<span class="string">'$3h$'</span>, <span class="string">'$3v$'</span>).plotFlows(sol, @(x) 3*x);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_20.png" vspace="5"/>
   <h2 id="25">
    Titles, Labels, and Legends
   </h2>
   <p>
    This section describes how to add text to plots using
    <tt>
     HybridPlotBuilder
    </tt>
    . The built-in MATLAB functions for adding labels and titles can also be used, but using
    <tt>
     HybridPlotBuilder
    </tt>
    offers the ability to easily configure default settings (text size, interpreter, etc.) and use automatically generated axis labels. The built-in
    <tt>
     legend
    </tt>
    function does not work with plots generated by
    <tt>
     HybridPlotBuilder
    </tt>
    .
   </p>
   <p>
    <h3>
     Axis Labels
    </h3>
   </p>
   <p>
    For state axes, labels are set via the
    <tt>
     labels
    </tt>
    function (or, optionally, the
    <tt>
     label
    </tt>
    function if there is only one label). Depending on the type of plot and whether auto-subplots is enabled, all components will either be grouped into a single label or each component will have its own label. All components are grouped into a single label if auto-subplots is
    <tt>
     'off'
    </tt>
    and the plot is generated using
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    , or
    <tt>
     plotHybrid
    </tt>
    (in other words, any plotting function except
    <tt>
     phasePlot
    </tt>
    ).
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder()<span class="keyword">...</span>
    .subplots(<span class="string">'off'</span>)<span class="keyword">...</span><span class="comment"> % This is the default</span>
    .label(<span class="string">'All Components'</span>)<span class="keyword">...</span>
    .plotFlows(sol_8D)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_21.png" vspace="5"/>
   <p>
    Alternatively, each component has its own
    <i>
     label
    </i>
    when each component has its own
    <i>
     axis
    </i>
    —either because each component is placed in its own subplot using auto-subplots or each component has its own axis in a single phase plot produced using
    <tt>
     plotPhase
    </tt>
    . In this case, the label for each component is set by passing multiple strings to
    <tt>
     HybridPlotBuilder.labels()
    </tt>
    .
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder()<span class="keyword">...</span>
    .labels(<span class="string">'Component 1'</span>, <span class="string">'Component 2'</span>)<span class="keyword">...</span>
    .plotPhase(sol)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_22.png" vspace="5"/>
   <p>
    If there are fewer labels provided than the number of component axes (or no labels are provided at all), then axis labels are automatically generated. The default format is
    <img alt="$x_1$" src="HybridPlotBuilder_demo_eq15101748249292083964.png" style="width:13px;height:9px;"/>
    ,
    <img alt="$x_2$" src="HybridPlotBuilder_demo_eq06755002702476203006.png" style="width:13px;height:9px;"/>
    , etc., but this can be modified by passing a format string to the function
    <tt>
     xLabelFormat
    </tt>
    . Any occurance of
    <tt>
     '%d'
    </tt>
    in the format string is substituted with the index number of the component.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .xLabelFormat(<span class="string">'$Z_{%d}$'</span>)<span class="keyword">...</span>
    .plotFlows(sol_8D.select(1:4))
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_23.png" vspace="5"/>
   <p>
    The labels for continuous-time and discrete-time axes (i.e.,
    <img alt="$t$" src="HybridPlotBuilder_demo_eq10146963226942718528.png" style="width:6px;height:10px;"/>
    and
    <img alt="$j$" src="HybridPlotBuilder_demo_eq06791872479074567463.png" style="width:6px;height:14px;"/>
    ) can be modified as follows. Using an empty string removes the label.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder()<span class="keyword">...</span>
    .tLabel(<span class="string">'$t$ [s]'</span>)<span class="keyword">...</span>
    .jLabel(<span class="string">'$j$ [count]'</span>)<span class="keyword">...</span>
    .plotHybrid(sol.select(1))
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_24.png" vspace="5"/>
   <p>
    <h3>
     Titles
    </h3>
   </p>
   <p>
    Titles can be set for each subplot via the
    <tt>
     titles
    </tt>
    functions (or, optionally, the
    <tt>
     title
    </tt>
    function if there is only one title).
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .titles(<span class="string">'Component 1'</span>, <span class="string">'Component 2'</span>)<span class="keyword">...</span>
    .plotFlows(sol)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_25.png" vspace="5"/>
   <p>
    If auto-subplots is
    <tt>
     'off'
    </tt>
    or a phase plot is generated, then there is only one subplot and thus only one title is used.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().title(<span class="string">'Phase Plot'</span>).plotPhase(sol)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_26.png" vspace="5"/>
   <p>
    <h3>
     Legend Entries
    </h3>
   </p>
   <p>
    The function
    <tt>
     HybridPlotBuilder.legend
    </tt>
    is used to add legend entries to plots. When using
    <tt>
     plotPhase
    </tt>
    , only one legend entry is used.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().legend(<span class="string">'Phase Plot'</span>).plotPhase(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_27.png" vspace="5"/>
   <p>
    Otherwise, when using
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    , or
    <tt>
     plotHybrid
    </tt>
    , one legend entry is used for each state component (this is true regardless of whether auto-subplots are
    <tt>
     'on'
    </tt>
    or
    <tt>
     'off'
    </tt>
    ).
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().color(<span class="string">'matlab'</span>)<span class="keyword">...</span>
    .legend(<span class="string">'Component 1'</span>, <span class="string">'Component 2'</span>, <span class="string">'Component 3'</span>, <span class="string">'Component 4'</span>)<span class="keyword">...</span>
    .plotFlows(sol_8D.select(1:4));
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_28.png" vspace="5"/>
   <p>
    Additional plots with legend entries can be added to the same figure by reusing the same
    <tt>
     HybridPlotBuilder
    </tt>
    object.
   </p>
   <pre class="codeinput">clf
hpb = HybridPlotBuilder().subplots(<span class="string">'on'</span>).color(<span class="string">'matlab'</span>);
hpb.legend(<span class="string">'$x_1$'</span>, <span class="string">'$x_2$'</span>).plotFlows(sol);
hold <span class="string">on</span>
hpb.legend(<span class="string">'$-x_1$'</span>, <span class="string">'$-x_2$'</span>).plotFlows(sol.transform(@(x) -x))
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_29.png" vspace="5"/>
   <p>
    To omit a component from the legend, set the label to an empty string.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .legend(<span class="string">''</span>, <span class="string">'Component 2'</span>)<span class="keyword">...</span>
    .plotFlows(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_30.png" vspace="5"/>
   <p>
    Graphic objects added to a figure without
    <tt>
     HybridPlotBuilder
    </tt>
    can be added to the legend by passing the graphic handle to
    <tt>
     addLegendEntry
    </tt>
    .
   </p>
   <pre class="codeinput">clf
pb = HybridPlotBuilder().legend(<span class="string">'Hybrid Plot'</span>).plotPhase(sol);
hold <span class="string">on</span>
axis <span class="string">equal</span>

<span class="comment">% Plot a circle.</span>
theta = linspace(0, 2*pi);
plt_handle = plot(10*cos(theta), 10*sin(theta), <span class="string">'black'</span>);

<span class="comment">% Pass the circle to the plot builder with the desired legend label 'Circle'.</span>
pb.addLegendEntry(plt_handle, <span class="string">'Circle'</span>);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_31.png" vspace="5"/>
   <p>
    To set legend properties, such as location and orientation, pass the legend labels to
    <tt>
     HybridPlotBuilder.legend
    </tt>
    as a cell array (enclosed with braces '{}') and pass name/value pairs in subsequent arguments. See
    <a href="matlab:doc('legend')">
     <tt>
      doc('legend')
     </tt>
    </a>
    for a description of legend properties.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .legend({<span class="string">'h'</span>, <span class="string">'v'</span>}, <span class="string">'Location'</span>, <span class="string">'eastoutside'</span>)<span class="keyword">...</span>
    .plotFlows(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_32.png" vspace="5"/>
   <p>
    The above method applies the same settings to the legends in all subplots. To modify legend options separately for each subplot, use the
    <tt>
     configurePlots
    </tt>
    function described below.
   </p>
   <p>
    <h3>
     Summary of How Many Lables, Titles, and Legend Entries Are Used
    </h3>
   </p>
   <p>
    In this subsection, we summarize and give examples of how many labels, titles, and legend entries are used, depending on whether auto-subplots are enabled and the choice of plotting function.
   </p>
   <p>
    <table>
     <caption style="caption-side:bottom">
      A * indicates that the property in
      that row has no effect on the text property in that column.
     </caption>
     <tr>
      <th style="border:none;">
      </th>
      <th>
       Component Labels
      </th>
      <th>
       Titles
      </th>
      <th>
       Legend Entries
      </th>
     </tr>
     <tr>
      <th>
       Auto-subplots
       <code>
        'off'
       </code>
      </th>
      <td>
       Single (unless
       <code>
        plotPhase()
       </code>
       )
      </td>
      <td>
       Single
      </td>
      <td>
       *
      </td>
     </tr>
     <tr>
      <th>
       Auto-subplots
       <code>
        'on'
       </code>
      </th>
      <td>
       Multiple: one label per subplot
      </td>
      <td>
       Multiple: one title per subplot
      </td>
      <td>
       *
      </td>
     </tr>
     <tr>
      <th>
       <code>
        plotPhase()
       </code>
      </th>
      <td>
       Multiple: one label per axis
      </td>
      <td>
       *
      </td>
      <td>
       Single
      </td>
     </tr>
     <tr>
      <th>
       <code>
        plotFlows()
       </code>
       ,
       <code>
        plotJumps()
       </code>
       , or
       <code>
        plotHybrid()
       </code>
      </th>
      <td>
       Single (unless auto-subplots is
       <code>
        'on'
       </code>
       )
      </td>
      <td>
       *
      </td>
      <td>
       Multiple: one legend entry per component
      </td>
     </tr>
    </table>
   </p>
   <p>
    <b>
     Example:
    </b>
    auto-subplots
    <tt>
     'off'
    </tt>
    and using
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    or
    <tt>
     plotHybrid
    </tt>
    .
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().color(<span class="string">'matlab'</span>)<span class="keyword">...</span>
    .subplots(<span class="string">'off'</span>)<span class="keyword">...</span><span class="comment"> % (default)</span>
    .label(<span class="string">'My Label'</span>)<span class="keyword">...</span><span class="comment"> % Single: auto-subplots is 'off' and using plotFlows.</span>
    .title(<span class="string">'My Title'</span>)<span class="keyword">...</span><span class="comment"> % Single: auto-subplots is 'off'.</span>
    .legend(<span class="string">'Legend 1'</span>, <span class="string">'Legend 2'</span>)<span class="keyword">...</span><span class="comment"> % One per component: using plotFlows</span>
    .plotFlows(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_33.png" vspace="5"/>
   <p>
    <b>
     Example:
    </b>
    auto-subplots
    <tt>
     'on'
    </tt>
    and using
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    or
    <tt>
     plotHybrid
    </tt>
    .
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder()<span class="keyword">...</span>
    .subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .labels(<span class="string">'Label 1'</span>, <span class="string">'Label 2'</span>)<span class="keyword">...</span><span class="comment"> % One per component: auto-subplots is 'on'</span>
    .titles(<span class="string">'Title 1'</span>, <span class="string">'Title 2'</span>)<span class="keyword">...</span><span class="comment"> % One per component: auto-subplots is 'on'</span>
    .legend(<span class="string">'Legend 1'</span>, <span class="string">'Legend 2'</span>)<span class="keyword">...</span><span class="comment"> % One per component: using plotFlows</span>
    .plotFlows(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_34.png" vspace="5"/>
   <p>
    <b>
     Example:
    </b>
    Using
    <tt>
     plotPhase
    </tt>
    (auto-subplots has no effect).
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder()<span class="keyword">...</span>
    .labels(<span class="string">'Label 1'</span>, <span class="string">'Label 2'</span>)<span class="keyword">...</span><span class="comment"> % One per component: using plotPhase</span>
    .title(<span class="string">'My Title'</span>)<span class="keyword">...</span><span class="comment"> % Single: using plotPhase</span>
    .legend(<span class="string">'My legend'</span>)<span class="keyword">...</span><span class="comment"> % Single: using plotPhase</span>
    .plotPhase(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_35.png" vspace="5"/>
   <p>
    <h3>
     Text Interpreters
    </h3>
   </p>
   <p>
    The default
    <a href="https://www.mathworks.com/help/matlab/ref/matlab.graphics.primitive.text-properties.html">
     text interpreter
    </a>
    in
    <tt>
     HybridPlotBuilder
    </tt>
    is
    <tt>
     latex
    </tt>
    . This can be changed by calling
    <tt>
     HybridPlotBuilder.titleInterpreter()
    </tt>
    or
    <tt>
     HybridPlotBuilder.labelInterpreter()
    </tt>
    with one of these values:
    <tt>
     'none'
    </tt>
    ,
    <tt>
     'tex'
    </tt>
    , or
    <tt>
     'latex'
    </tt>
    . The default labels automatically change to match the label interpreter.
   </p>
   <pre class="codeinput">HybridPlotBuilder().subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .titleInterpreter(<span class="string">'none'</span>)<span class="keyword">...</span>
    .labelInterpreter(<span class="string">'tex'</span>)<span class="keyword">...</span>
    .titles(<span class="string">'In this figure, ''tex'' is used for labels and ''none'' for titles'</span>,<span class="keyword">...</span>
            <span class="string">'In ''tex'', dollar signs do not indicate a switch to math mode'</span>) <span class="keyword">...</span>
    .labels(<span class="string">'z_1'</span>, <span class="string">'$z_2$'</span>)<span class="keyword">...</span>
    .plotFlows(sol)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_36.png" vspace="5"/>
   <h2 id="44">
    Filtering Solutions
   </h2>
   <p>
    Portions of solutions can be hidden with the
    <tt>
     filter
    </tt>
    function. In this example, we create a filter that only includes points where the second component (velocity) is negative. (If the time-step size along flows is large, deleted lines connected to filtered points may extends a noticible distance into the portion of the solution that should be visible.)
   </p>
   <pre class="codeinput">is_falling = sol.x(:,2) &lt; 0;
HybridPlotBuilder().subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .filter(is_falling)<span class="keyword">...</span>
    .plotFlows(sol)
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_37.png" vspace="5"/>
   <p>
    <h3>
     Example: Plotting System Modes
    </h3>
   </p>
   <p>
    Filtering is useful for plotting systems where an integer-value component indicates the mode of the system. Here, we create a 3D system with a continuous variable
    <img alt="$z \in \bf{R}^2$" src="HybridPlotBuilder_demo_eq07951407728512778987.png" style="width:43px;height:14px;"/>
    and a discrete variable
    <img alt="$q \in \{0, 1\}$" src="HybridPlotBuilder_demo_eq05638950275240174463.png" style="width:60px;height:15px;"/>
    . Points in the solution where
    <img alt="$q = 0$" src="HybridPlotBuilder_demo_eq14299508905615554741.png" style="width:33px;height:14px;"/>
    are plotted in blue, and points where
    <img alt="$q = 1$" src="HybridPlotBuilder_demo_eq16369041394849691070.png" style="width:33px;height:14px;"/>
    are plotted in black. The same
    <tt>
     HybridPlotBuilder
    </tt>
    object is used for both plots by saving it to the
    <tt>
     builder
    </tt>
    variable (this allows us to specify the labels only once and add a legend for both plots).
   </p>
   <pre class="codeinput">clf
system_with_modes = hybrid.examples.ExampleModesHybridSystem();

<span class="comment">% Create initial condition and solve.</span>
z0 = [-7; 7];
q0 = 0;
sol_modes = system_with_modes.solve([z0; q0], [0, 10], [0, 10], <span class="string">'silent'</span>);

<span class="comment">% Extract values for q-component.</span>
q = sol_modes.x(:, 3);

<span class="comment">% Plot the [1, 2] components (that is, the first two components) of</span>
<span class="comment">% sol_modes at all time steps where q == 0.</span>
builder = HybridPlotBuilder();
builder.title(<span class="string">'Phase Portrait'</span>) <span class="keyword">...</span>
    .labels(<span class="string">'$x_1$'</span>, <span class="string">'$x_2$'</span>) <span class="keyword">...</span>
    .legend(<span class="string">'$q = 0$'</span>) <span class="keyword">...</span>
    .filter(q == 0) <span class="keyword">...</span><span class="comment"> % Only plot points where q is 0.</span>
    .plotPhase(sol_modes.select([1,2]))
hold <span class="string">on</span> <span class="comment">% See the section below about 'hold on'</span>
<span class="comment">% Plot in black the solution (still only the [1,2] components) for all time</span>
<span class="comment">% steps where q == 1.</span>
builder.flowColor(<span class="string">'black'</span>) <span class="keyword">...</span>
    .jumpColor(<span class="string">'none'</span>) <span class="keyword">...</span>
    .legend(<span class="string">'$q = 1$'</span>) <span class="keyword">...</span>
    .filter(q == 1) <span class="keyword">...</span><span class="comment"> % Only plot points where q is 1.</span>
    .plotPhase(sol_modes.select([1,2]))
axis <span class="string">padded</span>
axis <span class="string">equal</span>
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_38.png" vspace="5"/>
   <p>
    <h3>
     Example: Showing when Bouncing Ball is Rising and Falling
    </h3>
   </p>
   <p>
    For the bouncing ball system, we can change the color of the plot based on whether the ball is falling.
   </p>
   <pre class="codeinput">clf
is_falling = sol.x(:, 2) &lt; 0;
pb = HybridPlotBuilder()<span class="keyword">...</span><span class="comment">.</span>
    .subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .filter(is_falling)<span class="keyword">...</span>
    .jumpColor(<span class="string">'none'</span>)<span class="keyword">...</span>
    .flowColor(<span class="string">'k'</span>)<span class="keyword">...</span>
    .legend(<span class="string">'Falling'</span>, <span class="string">'Falling'</span>)<span class="keyword">...</span>
    .plotFlows(sol);
hold <span class="string">on</span>
pb.filter(~is_falling)<span class="keyword">...</span>
    .flowColor(<span class="string">'g'</span>)<span class="keyword">...</span>
    .legend(<span class="string">'Rising'</span>, <span class="string">'Rising'</span>)<span class="keyword">...</span>
    .plotFlows(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_39.png" vspace="5"/>
   <h2 id="47">
    Replacing vs. Adding Plots to a Figure
   </h2>
   <p>
    By default, each call to a
    <tt>
     HybridPlotBuilder
    </tt>
    plot function overwrites the previous plots. In the following code, we call
    <tt>
     plotFlows
    </tt>
    twice. The first call plots a solution in blue and red, but the second call resets the figure and plots a solution in black and green.
   </p>
   <pre class="codeinput">tspan = [0 10];
jspan = [0 30];
sol1 = system.solve([10, 0], tspan, jspan, config);
sol2 = system.solve([ 5, 10], tspan, jspan, config);

clf
HybridPlotBuilder()<span class="keyword">...</span><span class="comment"> % Plots blue flows and red jumps by default.</span>
    .plotFlows(sol1.select(1))
HybridPlotBuilder().flowColor(<span class="string">'black'</span>).jumpColor(<span class="string">'green'</span>)<span class="keyword">...</span>
    .title(<span class="string">'Multiple Calls to $\texttt{plotFlows}$ with \texttt{hold off}'</span>) <span class="keyword">...</span>
    .plotFlows(sol2.select(1))
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_40.png" vspace="5"/>
   <p>
    To plot multiple graphs on the same figure, use
    <tt>
     hold on
    </tt>
    , similar to standard MATLAB plotting functions.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder().plotFlows(sol1.select(1)) <span class="comment">% Plots blue flows and red jumps by default.</span>
hold <span class="string">on</span>
HybridPlotBuilder().flowColor(<span class="string">'black'</span>).jumpColor(<span class="string">'green'</span>)<span class="keyword">...</span>
    .title(<span class="string">'Multiple Calls to $\texttt{plotFlows}$ with \texttt{hold on}'</span>)<span class="keyword">...</span>
    .plotFlows(sol2.select(1))
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_41.png" vspace="5"/>
   <h2 id="49">
    Modifying Defaults
   </h2>
   <p>
    The default values of all
    <tt>
     HybridPlotBuilder
    </tt>
    settings can be modified by calling 'set' on the 'defaults' property. The arguments are must be name-value pairs, where the name is a string that matches one of the properties in PlotSettings (names are case insensitive and underscores can be replaced with spaces).
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder.defaults.set(<span class="string">'auto_subplots'</span>, <span class="string">'on'</span>, <span class="keyword">...</span>
                             <span class="string">'Label Size'</span>, 14, <span class="keyword">...</span>
                             <span class="string">'Title Size'</span>, 16, <span class="keyword">...</span>
                             <span class="string">'label interpreter'</span>, <span class="string">'tex'</span>, <span class="keyword">...</span>
                             <span class="string">'title interpreter'</span>, <span class="string">'none'</span>, <span class="keyword">...</span>
                             <span class="string">'flow_color'</span>, <span class="string">'k'</span>, <span class="keyword">...</span>
                             <span class="string">'flow line width'</span>, 2, <span class="keyword">...</span>
                             <span class="string">'jump_color'</span>, <span class="string">'k'</span>, <span class="keyword">...</span>
                             <span class="string">'jump line width'</span>, 2, <span class="keyword">...</span>
                             <span class="string">'jump line style'</span>, <span class="string">':'</span>, <span class="keyword">...</span>
                             <span class="string">'jump start marker'</span>, <span class="string">'s'</span>, <span class="keyword">...</span>
                             <span class="string">'jump start marker size'</span>, 10, <span class="keyword">...</span>
                             <span class="string">'jump end marker'</span>, <span class="string">'none'</span>, <span class="keyword">...</span>
                             <span class="string">'x_label_format'</span>, <span class="string">'z_{%d}'</span>, <span class="keyword">...</span>
                             <span class="string">'t_label'</span>, <span class="string">'t [s]'</span>)
HybridPlotBuilder()<span class="keyword">...</span>
    .title(<span class="string">'Title'</span>)<span class="keyword">...</span>
    .legend(<span class="string">'Legend A'</span>, <span class="string">'Legend B'</span>)<span class="keyword">...</span>
    .plotFlows(sol);
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_42.png" vspace="5"/>
   <p>
    The defaults can be reset to their original value with the following command.
   </p>
   <pre class="codeinput">HybridPlotBuilder.defaults.reset()
</pre>
   <p>
    <h3>
     Setting Default Scaling
    </h3>
   </p>
   <p>
    MATLAB is inconsistent about the size of text and graphics in plots on different devices. To mitigate this difference, three values are included in the settings to adjust the size of text, lines, and markers.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder.defaults.set(<span class="string">'text scale'</span>, 1.5, <span class="keyword">...</span>
                                <span class="string">'line scale'</span>, 3, <span class="keyword">...</span>
                                <span class="string">'marker scale'</span>, 2)
<span class="comment">% Example output:</span>
HybridPlotBuilder()<span class="keyword">...</span>
    .title(<span class="string">'Title'</span>)<span class="keyword">...</span>
    .legend(<span class="string">'height'</span>)<span class="keyword">...</span>
    .plotFlows(sol.select(1));

HybridPlotBuilder.defaults.reset() <span class="comment">% Cleanup</span>
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_43.png" vspace="5"/>
   <p>
    To set the default values in every MATLAB session, create a script named 'startup.m' in the folder returned by the
    <tt>
     userpath()
    </tt>
    command. The commands in this script will run every time MATLAB starts.
   </p>
   <h2 id="53">
    Additional Configuration
   </h2>
   <p>
    There are numerous options for configuring the appearance of MATLAB plots that are not included explicitly in
    <tt>
     HybridPlotBuilder
    </tt>
    (see
    <a href="https://www.mathworks.com/help/matlab/ref/matlab.graphics.axis.axes-properties.html">
     here
    </a>
    ). For plots with a single subplot, the appearance can be modified just like any other MATLAB plot.
   </p>
   <pre class="codeinput">HybridPlotBuilder().plotPhase(sol);
grid <span class="string">on</span>
ax = gca;
ax.YAxisLocation = <span class="string">'right'</span>;
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_44.png" vspace="5"/>
   <p>
    Plots with multiple subplots can also be configured as described above by calling
    <tt>
     subplot(2, 1, 1)
    </tt>
    and making the desired modifications, then calling
    <tt>
     subplot(2, 1, 2)
    </tt>
    , etc., but that approach is messy and tediuous. Instead, the
    <tt>
     configurePlots
    </tt>
    function provides a cleaner alternative. A function handle is passed to
    <tt>
     configurePlots
    </tt>
    , which is then called by
    <tt>
     HybridPlotBuilder
    </tt>
    within each (sub)plot. The function handle passed to
    <tt>
     configurePlots
    </tt>
    must take two input arguments. The first is the axes for the subplot and the second is the index for the state component(s) plotted in the plot. For
    <tt>
     plotFlows
    </tt>
    ,
    <tt>
     plotJumps
    </tt>
    , and
    <tt>
     plotHybrid
    </tt>
    , this will be one integer, and for phase plots generated with
    <tt>
     plot
    </tt>
    , this will be a vector of two or three integers, depending on the dimension of the plot.
   </p>
   <pre class="codeinput">clf
HybridPlotBuilder()<span class="keyword">...</span>
    .subplots(<span class="string">'on'</span>)<span class="keyword">...</span>
    .legend(<span class="string">'A'</span>, <span class="string">'B'</span>)<span class="keyword">...</span>
    .configurePlots(@apply_plot_settings)<span class="keyword">...</span>
    .plotFlows(sol);

<span class="keyword">function</span> apply_plot_settings(ax, component_ndxs)
    title(ax, sprintf(<span class="string">'This is the plot of component %d'</span>, component_ndxs))
    <span class="comment">% Set the location of the legend in each plot to different positions.</span>
    <span class="keyword">switch</span> component_ndxs
        <span class="keyword">case</span> 1
            ax.Legend.Location = <span class="string">'northeast'</span>;
        <span class="keyword">case</span> 2
            ax.Legend.Location = <span class="string">'southeast'</span>;
    <span class="keyword">end</span>
    <span class="comment">% Configure grid</span>
    grid(ax, <span class="string">'on'</span>)
    grid(ax, <span class="string">'minor'</span>)
    ax.GridLineStyle = <span class="string">'--'</span>;
<span class="keyword">end</span>
</pre>
   <img alt="" hspace="5" src="HybridPlotBuilder_demo_45.png" vspace="5"/>
  </div>
  <!--
##### SOURCE BEGIN #####
%% Plotting Hybrid Arcs
% In this document, we describe how to generate plots of |HybridArc| objects
% using |HybridPlotBuilder|. 

%% Setup
% First, we create several |HybridArc| solution objects to use as examples
import hybrid.examples.*
config = HybridSolverConfig('Refine', 15); % 'Refine' option makes the plots smoother.
system = BouncingBall();
system_3D = Example3DHybridSystem();
sol    = system.solve([10, 0], [0 30], [0 30], config);
sol_3D = system_3D.solve([0; 1; 0], [0, 20], [0, 100], config);
sol_8D = HybridArc(sol.t, sol.j, sol.x(:, 1)*(1:8));

%% Basic Plotting
% The Hybrid Equations Toolbox provides two approaches to plotting hybrid
% solutions, depending the level of control required. The first approach,
% designed for quickly viewing solutions, is to 
% pass a |HybridArc| object to |plotFlows|, |plotJumps|,
% |plotHybrid|, or |plotPhase|.
% The |plotFlows| function plots each component of the solution versus
% discrete time $t$.
plotFlows(sol); % x vs. t

%%
% The |plotJumps| function plots each component of the solution versus
% discrete time $j$.
plotJumps(sol); % x vs. j

%%
% The |plotHybrid| function plots each component of the solution versus
% hybrid time $(t, j)$.
plotHybrid(sol); % x vs. (t, j)

%%
% The |plotPhase| function plots a 2D or 3D solution vector |x| in phase space.
plotPhase(sol); % x1 vs. x2
title('2D Phase Plot')
snapnow; clf
plotPhase(sol_3D)
title('3D Phase Plot')
view([63.6 28.2]) % Adjust the view angle.

%%
% For solutions with four or less components, |plotFlows|, |plotJumps|,
% |plotHybrid| plot each component in separate subplots, as shown above.
% Solutions with five or more components are plotted in
% a single subplot with each colors and a legend included to label each component.
plotFlows(sol_8D)

%% 
% The second plotting approach is to
% use the |HybridPlotBuilder| class explicitly (the first approach also uses
% |HybridPlotBuilder| "under the hood" to draw plots). This approach
% allows for extensive customization and is therefore, better suited for
% creation of plots for publication. The remainder of this document discusses
% how to use the second approach. The first step is to 
% create an instance of |HybridPlotBuilder|. 
hpb = HybridPlotBuilder();

%% 
% Properties are set by calling functions (described below) on the
% |HybridPlotBuilder| object.
hpb.flowColor('black'); % Set the flow color to black.

%% 
% To create a plot, one of the plotting functions |plotFlows|, |plotJumps|,
% |plotHybrid|, or |plotPhase| is called. Note that subplots are not created,
% by default.
hpb.plotFlows(sol)

%%
% In MATLAB R2016a and later, if the plot builder is only used once, 
% it can be used immediately without
% assigning it to a variable by _chaining_ a series of function calls.
%
%   HybridPlotBuilder().flowColor('black').plotFlows(sol);
%
% Prior to MATLAB R2016a, function calls cannot be chained
% directly after a constructor, so the code above must be 
% split into a variable assignment, followed by the function calls:
% 
%   hpb = HybridPlotBuilder();
%   hpb.flowColor('black').plotFlows(sol);

%% Automatic Subplots
% Automatic subplots can be enabled by calling
% |HybridPlotBuilder.subplots('on')|.
% When auto-subplots is |'on'| and |plotFlows|, |plotJumps|, or |plotHybrid| is
% called, then a subplot is created for each plotted state component. If, on the
% otherhand, |plotPhase| is called, then a single subplot is created. If the
% current figure did not, previously, have the correct number of subplots, then
% the figure is cleared before plotting.
HybridPlotBuilder().subplots('on').plotFlows(sol)

%%
% When auto-subplots is |'off'|, all plots are placed in the current axes 
% (the default value is |'off'|).
clf % clear figure. Otherwise previous subplots are reused.
subplot(2, 1, 1)
HybridPlotBuilder().subplots('off').plotFlows(sol_8D)
subplot(2, 1, 2)
HybridPlotBuilder().subplots('off').plotPhase(sol)
axis padded

%%
% At this point, if we call a plotting function with auto-subplots |'on'|, then
% the figure is reset to the correct number of subplots.

%    <- No 'clf' here. 
HybridPlotBuilder().subplots('on').plotPhase(sol)

%% Choosing Components to Plot
% Often, you may wish to plot only some of the components in a |HybridArc| 
% object |hybrid_arc|. To select particular components of |hybrid_arc|, call 
% <matlab:doc('HybridArc.select') |hybrid_arc.select(ndxs)|>
% where |ndxs| is a vector containing the indices of the components you wish to
% plot. 
% Then, simply pass the output to one of the plotting functions.
% For example, to plot components 1 and 2, pass the array |[1, 2]| 
% or (equivalently) |1:2| to |select|.
clf
plotPhase(sol_3D.select([1,2]));

%% 
% To switch the order of components in the plot, simply switch the order in the
% array. Note that the labels $x_1$ and $x_2$ 
% do not update to reflect the switched order.
HybridPlotBuilder().plotPhase(sol_3D.select([2,1]));

%% Plotting Other Values
% It is possible to plot values contained in an array while using the hybrid
% time domain from a given |HybridArc|.  
% To accomplish this, pass a |HybridArc| object as the first argument to
% a plotting function and pass the
% array of values as the second argument.
% The number of rows in the values array must match the number of entries
% in |sol.t|.
clf
height = sol.x(:, 1); % Extract height component
HybridPlotBuilder().plotFlows(sol, -height) % Plot negative height
title('Negative Height')
ylabel('$x_1$')

%% 
% Alternatively, a function handle can be evaluated and plotted at each time
% step in a |HybridArc|. The evaluation of the function is done via 
% <matlab:doc('HybridArc.evaluateFunction') |HybridArc.evaluateFunction()|>.
g = system.gamma; % gravity
HybridPlotBuilder().plotFlows(sol, @(x) g*x(1) + 0.5*x(2)^2); 
title('Total Energy')
ylabel('$E$')

%% 
% The function handle passed to plotting function must have the input arguments 
% |@(x)|, |@(x, t)| or |@(x, t, j)| and return a column vector.

%% Customizing Plot Appearance
% The following functions modify the appearance of flows.
HybridPlotBuilder()...
    .flowColor('black')...
    .flowLineWidth(2)...
    .flowLineStyle(':')...
    .plotFlows(sol.select(1))

%% 
% Similarly, we can change the appearance of jumps.
HybridPlotBuilder()...
    .jumpColor('m')... % magenta
    .jumpLineWidth(1)...
    .jumpLineStyle('-.')...
    .jumpStartMarker('+')...
    .jumpStartMarkerSize(16)...
    .jumpEndMarker('o')...
    .jumpEndMarkerSize(10)...
    .plotPhase(sol_3D.select(1:2))

%% 
% To configure the the jump markers on _both_ sides of jumps with a single
% function call, omit 'Start' and 'End' from the function names:
HybridPlotBuilder()...
    .jumpMarker('s')... % square
    .jumpMarkerSize(12)...
    .plotPhase(sol_3D.select(1:2))

%% 
% To hide jumps or flows, set the corresponding color to |'none'|. To hide jump
% markers only, but show jump lines set the marker style to |'none'|. Similarly,
% to hide only jump lines, set the jump line style to |'none'|.
HybridPlotBuilder()...
    .flowColor('none')...
    .jumpEndMarker('none')...
    .jumpLineStyle('none')...
    .plotFlows(sol.select(2))
title('Start of Each Jump') % An alternative way to add titles is shown below.
ylabel('$x_2$')

%%
% Sequences of colors can be set by passing a cell array to
% the color functions. When auto-subplots are off, the color
% that each component is plotted rotates through the given colors. The following
% commands create a plot where the first 
% component is plotted with blue flows and red jumps, and the second component
% is plotted with black flows and green jumps. (If the solution had a third
% component, the colors would cycle back to blue flows and red jumps.)
clf
HybridPlotBuilder().subplots('off')...
    .flowColor({'blue', 'black'})...
    .jumpColor({'red', 'green'})...
    .legend('Component 1', 'Component 2')... % The 'legend' function is described below.
    .plotFlows(sol);

%%
% When auto-subplots are enabled, then all the plots added by a single call to a
% plotting function are the same color, and all the plots added by the next call
% to a plotting function are the next color, and so on. Note, here, we set both
% flow and jump color via the |color| function. Furthermore, the |'matlab'|
% argument tells |HybridPlotBuilder| to use the default colors used by MATLAB plots. 
hpb = HybridPlotBuilder().subplots('on').color('matlab');
hold on
hpb.legend('$h$', '$v$').plotFlows(sol);
hpb.legend('$2h$', '$2v$').plotFlows(sol, @(x) 2*x);
hpb.legend('$3h$', '$3v$').plotFlows(sol, @(x) 3*x);

%% Titles, Labels, and Legends
% This section describes how to add text to plots using |HybridPlotBuilder|. 
% The built-in MATLAB functions
% for adding labels and titles can also be used, but using
% |HybridPlotBuilder| offers the ability to easily configure default settings (text
% size, interpreter, etc.) and use automatically generated axis labels. 
% The built-in |legend| function does not work with plots generated by
% |HybridPlotBuilder|.
% 
% <html><h3>Axis Labels</h3></html>
% 
% For state axes, labels are set via the |labels| function (or, optionally,
% the |label| function if there is only one label). 
% Depending on the type of plot and whether auto-subplots is enabled, all
% components will either be grouped into a single label or each
% component will have its own label. 
% All components are grouped into a single label if auto-subplots is |'off'| and
% the plot is generated using |plotFlows|, |plotJumps|, or |plotHybrid| 
% (in other words, any plotting function except |phasePlot|).
clf
HybridPlotBuilder()...
    .subplots('off')... % This is the default
    .label('All Components')...
    .plotFlows(sol_8D)

%% 
% Alternatively, each component has its own _label_ when each component has its
% own _axis_â€”either because each component is placed in its own
% subplot using auto-subplots or each component
% has its own axis in a single phase plot produced using |plotPhase|.
% In this case, the label for each component is set by passing multiple strings
% to |HybridPlotBuilder.labels()|.
clf
HybridPlotBuilder()...
    .labels('Component 1', 'Component 2')...
    .plotPhase(sol)

%% 
% If there are fewer labels provided than the number of component axes (or no
% labels are provided at all), then axis labels are automatically generated.
% The default format is $x_1$, $x_2$, etc., but this can be modified by passing
% a format string to the function |xLabelFormat|.
% Any occurance of |'%d'| in the format string is substituted with the index
% number of the component.
clf
HybridPlotBuilder().subplots('on')...
    .xLabelFormat('$Z_{%d}$')...
    .plotFlows(sol_8D.select(1:4))

%%
% The labels for continuous-time and discrete-time axes (i.e., $t$ and $j$) can
% be modified as follows. Using an empty string removes the label.
clf
HybridPlotBuilder()...
    .tLabel('$t$ [s]')...
    .jLabel('$j$ [count]')...
    .plotHybrid(sol.select(1))

%%
% 
% <html><h3>Titles</h3></html>
% 
% Titles can be set for each subplot via the |titles| functions (or, optionally,
% the |title| function if there is only one title). 
clf
HybridPlotBuilder().subplots('on')...
    .titles('Component 1', 'Component 2')...
    .plotFlows(sol)

%% 
% If auto-subplots is |'off'| or a phase plot is generated, then there is only one
% subplot and thus only one title is used.
clf
HybridPlotBuilder().title('Phase Plot').plotPhase(sol)

%% 
% 
% <html><h3>Legend Entries</h3></html>
% 
% The function |HybridPlotBuilder.legend| is used to add legend entries to
% plots. When using |plotPhase|, only one legend entry is used. 
clf
HybridPlotBuilder().legend('Phase Plot').plotPhase(sol);

%%
% Otherwise, when using |plotFlows|, |plotJumps|, or |plotHybrid|, one
% legend entry is used for each state component (this is true regardless of
% whether auto-subplots are |'on'| or |'off'|). 
clf
HybridPlotBuilder().color('matlab')...
    .legend('Component 1', 'Component 2', 'Component 3', 'Component 4')...
    .plotFlows(sol_8D.select(1:4));

%% 
% Additional plots with legend entries can be added to the same figure by
% reusing the same |HybridPlotBuilder| object.
clf
hpb = HybridPlotBuilder().subplots('on').color('matlab');
hpb.legend('$x_1$', '$x_2$').plotFlows(sol);
hold on
hpb.legend('$-x_1$', '$-x_2$').plotFlows(sol.transform(@(x) -x))

%% 
% To omit a component from the legend, set the label to an empty string.
clf
HybridPlotBuilder().subplots('on')...
    .legend('', 'Component 2')...
    .plotFlows(sol);

%%
% Graphic objects added to a figure without |HybridPlotBuilder|
% can be added to the legend by passing the graphic handle to |addLegendEntry|.
clf
pb = HybridPlotBuilder().legend('Hybrid Plot').plotPhase(sol);
hold on
axis equal

% Plot a circle.
theta = linspace(0, 2*pi);
plt_handle = plot(10*cos(theta), 10*sin(theta), 'black');

% Pass the circle to the plot builder with the desired legend label 'Circle'.
pb.addLegendEntry(plt_handle, 'Circle');

%%
% To set legend properties, such as location and orientation, pass the legend
% labels to |HybridPlotBuilder.legend| as a cell array (enclosed with braces
% '{}') and pass name/value pairs in subsequent arguments. 
% See <matlab:doc('legend') |doc('legend')|> for a description of legend properties.
clf
HybridPlotBuilder().subplots('on')...
    .legend({'h', 'v'}, 'Location', 'eastoutside')...
    .plotFlows(sol);

%%
% The above method applies the same settings to the legends in all subplots. 
% To modify legend options separately for each subplot, use the |configurePlots|
% function described below.

%% 
% 
% <html><h3>Summary of How Many Lables, Titles, and Legend Entries Are Used</h3></html>
% 
% In this subsection, we summarize and give examples of how many labels, titles,
% and legend entries are used, depending on whether auto-subplots are enabled and the
% choice of plotting function.

%%
% 
% <html>
% <table>
%   <caption style="caption-side:bottom">
%       A * indicates that the property in
%       that row has no effect on the text property in that column.       
%   </caption>
%   <tr>
%     <th style='border:none;'></th>
%     <th>Component Labels</th>
%     <th>Titles</th>
%     <th>Legend Entries</th>
%   </tr>
%   <tr>
%     <th> Auto-subplots <code>'off'</code></th>
%     <td> Single (unless <code>plotPhase()</code>) </td> 
%     <td> Single </td> 
%     <td> * </td>
%   </tr>
%   <tr>
%     <th> Auto-subplots <code>'on'</code> </th> 
%     <td> Multiple: one label per subplot </td> 
%     <td> Multiple: one title per subplot </td> 
%     <td> * </td>
%   </tr>
%   <tr>
%     <th> <code>plotPhase()</code> </th> 
%     <td> Multiple: one label per axis </td> 
%     <td> * </td> 
%     <td>Single</td>
%   </tr>
%   <tr>
%     <th> <code>plotFlows()</code>, <code>plotJumps()</code>, or <code>plotHybrid()</code> </th> 
%     <td> Single (unless auto-subplots is <code>'on'</code>) </td> 
%     <td> * </td> 
%     <td> Multiple: one legend entry per component </td>
%   </tr>
% </table>
% </html>   
%

%%
% *Example:* auto-subplots |'off'| and using |plotFlows|, |plotJumps| or |plotHybrid|. 
clf
HybridPlotBuilder().color('matlab')...
    .subplots('off')... % (default)
    .label('My Label')... % Single: auto-subplots is 'off' and using plotFlows.
    .title('My Title')... % Single: auto-subplots is 'off'.
    .legend('Legend 1', 'Legend 2')... % One per component: using plotFlows
    .plotFlows(sol);
%%
% *Example:* auto-subplots |'on'| and using |plotFlows|, |plotJumps| or |plotHybrid|. 
clf
HybridPlotBuilder()...
    .subplots('on')...
    .labels('Label 1', 'Label 2')... % One per component: auto-subplots is 'on'
    .titles('Title 1', 'Title 2')... % One per component: auto-subplots is 'on'
    .legend('Legend 1', 'Legend 2')... % One per component: using plotFlows
    .plotFlows(sol);
%%
% *Example:* Using |plotPhase| (auto-subplots has no effect).
clf
HybridPlotBuilder()...
    .labels('Label 1', 'Label 2')... % One per component: using plotPhase
    .title('My Title')... % Single: using plotPhase
    .legend('My legend')... % Single: using plotPhase
    .plotPhase(sol);

%% 
% 
% <html><h3>Text Interpreters</h3></html>
% 
% The default 
% <https://www.mathworks.com/help/matlab/ref/matlab.graphics.primitive.text-properties.html text interpreter> 
% in |HybridPlotBuilder| is |latex|. This can be changed by calling
% |HybridPlotBuilder.titleInterpreter()| or 
% |HybridPlotBuilder.labelInterpreter()| with one of these values:
% |'none'|, |'tex'|, or |'latex'|. The default labels automatically change to
% match the label interpreter.
HybridPlotBuilder().subplots('on')...
    .titleInterpreter('none')...
    .labelInterpreter('tex')...
    .titles('In this figure, ''tex'' is used for labels and ''none'' for titles',...
            'In ''tex'', dollar signs do not indicate a switch to math mode') ...
    .labels('z_1', '$z_2$')...
    .plotFlows(sol)

%% Filtering Solutions
% Portions of solutions can be hidden with the |filter| function. In this
% example, we create a filter that only includes points where the second
% component (velocity) is negative. (If the time-step size
% along flows is large, deleted lines connected to filtered points may
% extends a noticible distance into the portion of the solution that should
% be visible.)
is_falling = sol.x(:,2) < 0;
HybridPlotBuilder().subplots('on')...
    .filter(is_falling)...
    .plotFlows(sol)

%% 
% 
% <html><h3>Example: Plotting System Modes</h3></html>
% 
% Filtering is useful for plotting systems where an integer-value
% component indicates the mode of the system. 
% Here, we create a 3D system with a continuous variable $z \in \bf{R}^2$
% and a discrete variable $q \in \{0, 1\}$. Points in the solution where 
% $q = 0$ are plotted in blue, and points where $q = 1$ are plotted in
% black. The same |HybridPlotBuilder| object is used for both plots by saving it 
% to the |builder| variable (this allows us to specify the labels only
% once and add a legend for both plots). 
clf
system_with_modes = hybrid.examples.ExampleModesHybridSystem();

% Create initial condition and solve.
z0 = [-7; 7];
q0 = 0;
sol_modes = system_with_modes.solve([z0; q0], [0, 10], [0, 10], 'silent');

% Extract values for q-component.
q = sol_modes.x(:, 3);

% Plot the [1, 2] components (that is, the first two components) of
% sol_modes at all time steps where q == 0. 
builder = HybridPlotBuilder();
builder.title('Phase Portrait') ...
    .labels('$x_1$', '$x_2$') ...
    .legend('$q = 0$') ...
    .filter(q == 0) ... % Only plot points where q is 0.
    .plotPhase(sol_modes.select([1,2]))
hold on % See the section below about 'hold on'
% Plot in black the solution (still only the [1,2] components) for all time
% steps where q == 1. 
builder.flowColor('black') ...
    .jumpColor('none') ...
    .legend('$q = 1$') ...
    .filter(q == 1) ... % Only plot points where q is 1.
    .plotPhase(sol_modes.select([1,2]))
axis padded
axis equal

%%
% 
% <html><h3>Example: Showing when Bouncing Ball is Rising and Falling</h3></html>
% 
% For the bouncing ball system, we can change the color of the plot based on
% whether the ball is falling.
clf
is_falling = sol.x(:, 2) < 0;
pb = HybridPlotBuilder()....
    .subplots('on')...
    .filter(is_falling)...
    .jumpColor('none')...
    .flowColor('k')...
    .legend('Falling', 'Falling')...
    .plotFlows(sol);
hold on
pb.filter(~is_falling)...
    .flowColor('g')...
    .legend('Rising', 'Rising')...
    .plotFlows(sol);

%% Replacing vs. Adding Plots to a Figure
% By default, each call to a |HybridPlotBuilder| plot function overwrites the 
% previous plots. In the following code, we call |plotFlows| twice. The
% first call plots a solution in blue and red, but the second call resets the figure
% and plots a solution in black and green.
tspan = [0 10];
jspan = [0 30];
sol1 = system.solve([10, 0], tspan, jspan, config);
sol2 = system.solve([ 5, 10], tspan, jspan, config);

clf
HybridPlotBuilder()... % Plots blue flows and red jumps by default.
    .plotFlows(sol1.select(1))
HybridPlotBuilder().flowColor('black').jumpColor('green')...
    .title('Multiple Calls to $\texttt{plotFlows}$ with \texttt{hold off}') ...
    .plotFlows(sol2.select(1))
%% 
% To plot multiple graphs on the same figure, use |hold on|, similar to
% standard MATLAB plotting functions.
clf
HybridPlotBuilder().plotFlows(sol1.select(1)) % Plots blue flows and red jumps by default.
hold on
HybridPlotBuilder().flowColor('black').jumpColor('green')...
    .title('Multiple Calls to $\texttt{plotFlows}$ with \texttt{hold on}')...
    .plotFlows(sol2.select(1))

%% Modifying Defaults
% The default values of all |HybridPlotBuilder| settings can be modified by
% calling 'set' on the 'defaults' property. The arguments are must be name-value
% pairs, where the name is a string that matches one of the
% properties in PlotSettings (names are case insensitive and underscores can be
% replaced with spaces). 
clf
HybridPlotBuilder.defaults.set('auto_subplots', 'on', ...
                             'Label Size', 14, ...
                             'Title Size', 16, ...
                             'label interpreter', 'tex', ...
                             'title interpreter', 'none', ...
                             'flow_color', 'k', ...
                             'flow line width', 2, ...
                             'jump_color', 'k', ...
                             'jump line width', 2, ...
                             'jump line style', ':', ...
                             'jump start marker', 's', ...
                             'jump start marker size', 10, ...
                             'jump end marker', 'none', ...
                             'x_label_format', 'z_{%d}', ...
                             't_label', 't [s]')
HybridPlotBuilder()...
    .title('Title')...
    .legend('Legend A', 'Legend B')...
    .plotFlows(sol);

%% 
% The defaults can be reset to their original value with the following command.
HybridPlotBuilder.defaults.reset()

%%
% 
% <html><h3>Setting Default Scaling</h3></html>
% 
% MATLAB is inconsistent about the size of text and graphics in plots on
% different devices. To mitigate this difference, three values are included in
% the settings to adjust the size of text, lines, and markers.
clf
HybridPlotBuilder.defaults.set('text scale', 1.5, ...
                                'line scale', 3, ...
                                'marker scale', 2)
% Example output:
HybridPlotBuilder()...
    .title('Title')...
    .legend('height')...
    .plotFlows(sol.select(1));

HybridPlotBuilder.defaults.reset() % Cleanup

%%
% To set the default values in every MATLAB session, create a script named
% 'startup.m' in the folder returned by the |userpath()| command. 
% The commands in this script will run every time MATLAB starts.

%% Additional Configuration
% There are numerous options for configuring the appearance of MATLAB plots
% that are not included explicitly in |HybridPlotBuilder| (see
% <https://www.mathworks.com/help/matlab/ref/matlab.graphics.axis.axes-properties.html
% here>).
% For plots with a single subplot, the appearance can be modified just like any
% other MATLAB plot.
HybridPlotBuilder().plotPhase(sol);
grid on
ax = gca;
ax.YAxisLocation = 'right';

%%
% Plots with multiple subplots can also be configured as described above by
% calling |subplot(2, 1, 1)| and making the desired modifications, then
% calling |subplot(2, 1, 2)|, etc., but that approach 
% is messy and tediuous. Instead, the |configurePlots| function provides a
% cleaner alternative. A function handle is passed to |configurePlots|,
% which is then called by |HybridPlotBuilder| within each (sub)plot.
% The function handle passed to |configurePlots| must take two input
% arguments. The first is the axes for the subplot and the second is the index
% for the state component(s) plotted in the plot. For |plotFlows|, |plotJumps|,
% and |plotHybrid|, this will be one 
% integer, and for phase plots generated with |plot|, this will be a vector of
% two or three integers, depending on the dimension of the plot.
clf
HybridPlotBuilder()...
    .subplots('on')...
    .legend('A', 'B')...
    .configurePlots(@apply_plot_settings)...
    .plotFlows(sol);

function apply_plot_settings(ax, component_ndxs)
    title(ax, sprintf('This is the plot of component %d', component_ndxs))
    % Set the location of the legend in each plot to different positions.
    switch component_ndxs 
        case 1
            ax.Legend.Location = 'northeast';
        case 2
            ax.Legend.Location = 'southeast';
    end
    % Configure grid
    grid(ax, 'on')
    grid(ax, 'minor')
    ax.GridLineStyle = 'REPLACE_WITH_DASH_DASH';
end
##### SOURCE END #####
-->
 </body>
</html>