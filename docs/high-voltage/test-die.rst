.. _hv-test-die:

Test die
========

A gf180mcu test die of 146 standard structures and 11 large wells, on
the half slot of a wafer.space run, measures how a well can be terminated
to hold up to 57 V above the substrate. It breaks down wells with
different edges and compares the results with device simulation.

:doc:`test-die/structures`
   The questions the die answers, the anatomy of a structure, each group
   of structures with its dimensions, and the floor plan with pad
   positions.
:doc:`test-die/layout`
   Renders of the submitted layout: the whole die, its layers, the pads
   by what they connect to, and where the area goes.
:doc:`test-die/catalogue`
   One entry for every structure on the die: what it tests, how it works,
   what it is compared with, how it is measured and what is predicted.
:doc:`test-die/method`
   The six measurement procedures, the order of work, and the table that
   turns the results into a conclusion about the process.
:doc:`test-die/predictions`
   How the breakdown voltage of each structure is simulated, the
   assumptions behind it, and the predicted values.

:doc:`test-die/submission`
   The slot, the build steps, the checks the layout passes and the file
   to submit.
:doc:`test-die/reproduction`
   The command that rebuilds each result, from the layout to the
   comparison of measurements, and what a pass looks like.

.. toctree::
   :hidden:

   test-die/structures
   test-die/layout
   test-die/catalogue
   test-die/method
   test-die/predictions
   test-die/submission
   test-die/reproduction
