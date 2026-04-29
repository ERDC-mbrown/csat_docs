Input Files
===========

As described in the :doc:`quickstart`, the downloaded CSAT input files are stored in:

.. code-block:: none

   CSAT_distribution\data\CEXYZ\

where ``CEXYZ`` is the district symbol. The contents of the ``data`` directory are
detailed in this section.

Required Input Files
--------------------

NetCDF Files Containing Bathymetry
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each reach surveyed by the district has a bathymetry file with the following naming
convention:

.. code-block:: none

   <reach name>.nc

where ``<reach name>`` is the name of the reach within the National Channel Framework
(USACE 2023). The bathymetry is stored within NetCDF4 files and each file contains the
following variables:

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Variable
     - Dimensions
     - Description
   * - ``time``
     - nTime × 1
     - Timestamps of bathymetric surveys, formatted as YYYYMMDD strings. May also be
       called ``Time`` in legacy file versions.
   * - ``points``
     - nPoints × 1
     - Integer indices of the points within the reach.
   * - ``latitudes``
     - nPoints × 1
     - Northing (in feet, local State Plane) of each bathymetric survey point. Note
       that the variable name is a legacy remnant; values are in projected feet, not
       degrees latitude.
   * - ``longitudes``
     - nPoints × 1
     - Easting (in feet, local State Plane) of each bathymetric survey point.
   * - ``elevations``
     - nPoints × nTime
     - Depth at each survey point for each survey. **Positive down** — a point 40 ft
       below the survey datum has a value of +40 ft. Missing data is represented by a
       fill value of 9999.
   * - ``surveyID``
     - 50 × nTime
     - District-generated eHydro survey ID for each survey. Padded with spaces to
       exactly 50 characters.
   * - ``crsSTPL``
     - —
     - Placeholder integer for Coordinate Reference System attributes.

.. note::
   Although CSAT bathymetry can be conceptualized as a three-dimensional time stack of
   data, in practice CSAT reduces it to a two-dimensional dataset by assigning a unique
   index (the ``points`` variable) to each survey point. Geographic coordinates are
   stored as separate ``latitudes`` and ``longitudes`` variables.

Uniform Points Table
~~~~~~~~~~~~~~~~~~~~~

Within the downloaded data directory, there is a text file named:

.. code-block:: none

   uniform_pts_table_CEXYZ.txt

This file contains information about all bathymetric surveys for all reaches surveyed
by the district. It is a comma-separated table viewable in Microsoft Excel and contains
the following eight columns:

.. list-table::
   :header-rows: 1
   :widths: 10 25 65

   * - Column
     - Name
     - Description
   * - A
     - ``SurveyDateStamp``
     - Date of the bathymetric survey in YYYYMMDD format.
   * - B
     - ``SurveyType``
     - Survey type designator: ``CS`` (condition survey), ``BD`` (before-dredge), or
       ``AD`` (after-dredge). **Empty after initial download** — CSAT automatically
       determines the survey type. Users may manually populate this column; see
       :ref:`user-flagged-ad`.
   * - C
     - ``SurveyID``
     - District-assigned eHydro survey name.
   * - D
     - ``Reach_Name``
     - Name of the reach containing the survey data.
   * - E
     - ``Reach_ID``
     - Reach identifier within the National Channel Framework (NCF).
   * - F
     - ``Cell_Size``
     - Length of one side of the square bathymetric survey cell, in feet.
   * - G
     - ``Use``
     - Boolean (1 = yes, 0 = no) indicating whether CSAT should use this survey when
       calculating shoaling rates. All surveys default to 1 after download. Set to 0
       to discard a survey; see :ref:`survey-pair-rates`.
   * - H
     - ``pctCoverage``
     - Percentage of total reach area covered by the survey. Values near 0% indicate
       minimal coverage; values near 100% indicate nearly full reach coverage.

Reach Table
~~~~~~~~~~~

The last file included with the downloaded data is a text file named:

.. code-block:: none

   reach_table_CEXYZ.txt

This file contains information about each reach in the district. It is comma-delimited
and contains the following eleven columns:

.. list-table::
   :header-rows: 1
   :widths: 10 25 65

   * - Column
     - Name
     - Description
   * - A
     - ``Reach_ID``
     - Name of the reach within the National Channel Framework (NCF).
   * - B
     - ``Sheet_Name``
     - Name of the plot sheet which includes the reach.
   * - C
     - ``Reach_Name``
     - Name of the reach.
   * - D
     - ``Depth``
     - Authorized depth of the reach, in feet relative to the local survey datum.
   * - E
     - ``Depth_Proj``
     - Maintained depth of the reach, in feet relative to the local survey datum.
   * - F
     - ``Name``
     - Name of the project.
   * - G
     - ``Projection``
     - Name of the local State Plane, corresponding to the ``latitudes`` and
       ``longitudes`` variables in the NetCDF files.
   * - H
     - ``CCR_group``
     - Channel Condition Report group.
   * - I
     - ``CCR_line_1``
     - Channel Condition Report comment line 1.
   * - J
     - ``CCR_line_2``
     - Channel Condition Report comment line 2.
   * - K
     - ``raster_cel``
     - Length of one side of the square bathymetric survey cell, in feet.

.. note::
   Although CSAT will run without any modification of ``reach_table.txt``, users can
   optionally add columns ``VolPercent`` and ``VolElevChange`` to designate
   reach-by-reach volume loss thresholds for identifying dredging events. See
   :ref:`auto-volume-loss` for detailed instructions.

.. _optional-inputs:

Optional Inputs
---------------

The :doc:`quickstart` runs CSAT using default parameters and all available bathymetric
data. Individual project needs may necessitate altering one or more optional parameters.
All optional parameters are modified within ``Run_CSAT.bat``.

Start and End Dates for Analysis
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By default, the CSAT shoaling rate analysis begins with the earliest available eHydro
survey and ends with the latest. However, in certain scenarios it may be desirable to
limit the analysis to a user-defined window of time. For example, research suggests
that shoaling rates may increase after new work dredging because the wider, deeper
channel is a more efficient sediment trap (Rosati 2005; Wise and Mouraenko 2007). A
more accurate forecast may therefore be obtained by limiting the analysis to a period
when maintained depth and channel width were constant.

To update the start or end date for analysis, open ``Run_CSAT.bat`` in a text editor
and locate the start/end date block. Delete the ``REM`` comment designator from the
relevant line and enter the desired date:

.. code-block:: bat

   rem To set a start date, delete REM from the following line:
   set start_date=YYYYMMDD1

   rem To set an end date, delete REM from the following line:
   set end_date=YYYYMMDD2

.. warning::
   Ensure there are **no spaces** before or after the equal sign — extra spaces will
   cause CSAT to fail. If both dates are set manually, ensure ``end_date`` is later in
   time than ``start_date``. Reversing the values will result in no analysis being
   performed.

Shoaling Rate Averaging Method
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

CSAT generates a representative shoaling rate for each bathymetric survey cell by
averaging measured shoaling rates from all possible combinations of elevation
measurements. Four averaging methods are available, as summarized in the table below.
Additional details on the underlying calculations are provided in
:ref:`representative-shoaling-rates`.

.. list-table::
   :header-rows: 1
   :widths: 30 40 30

   * - Method
     - ``RASTER_TYPE`` Value
     - Description
   * - Simple Average
     - ``AvgRate_ftPerYr``
     - Equal weight assigned to all survey pairs.
   * - **Weighted Average** *(default)*
     - ``WeightedAvgRate_ftPerYr``
     - Survey pairs weighted by the time elapsed between surveys. Longer intervals carry
       greater weight.
   * - Endpoint Average
     - ``EndpointAvgRate_FirstLast_ftPerYr``
     - Uses the first and last surveys in each dredge-separated block only.
   * - Weighted Average with Spatial Filtering
     - ``WeightedAvgRate_MedFilt_ftPerYr``
     - Weighted average with a 7×7 kernel median spatial filter applied.

To apply an alternate method, open ``Run_CSAT.bat``, locate the ``RASTER_TYPE`` line,
delete the ``REM`` designator, and replace the method name. For example, to use the
endpoint average:

.. code-block:: bat

   set RASTER_TYPE=EndpointAvgRate_FirstLast_ftPerYr

Other Optional Inputs
~~~~~~~~~~~~~~~~~~~~~~~

Additional optional parameters are summarized in the table below.

.. list-table::
   :header-rows: 1
   :widths: 25 20 40 15

   * - Parameter
     - Default
     - Description
     - See
   * - ``date_merge_window``
     - 10 days
     - Window of time in which surveys may be merged into a single survey if they meet
       specific criteria.
     - :ref:`merging-surveys`
   * - ``end_date``
     - Latest survey
     - End date for CSAT analysis. Surveys after this date are discarded.
     - :ref:`optional-inputs`
   * - ``PCTTHRESH``
     - 2.5%
     - Threshold percent change in volume. If the percent volume change between
       consecutive surveys is negative and exceeds this magnitude, CSAT assumes the
       later survey is an AD survey.
     - :ref:`auto-volume-loss`
   * - ``RASTER``
     - True
     - Boolean to enable or disable creation of GeoTIFF images of the final survey
       and shoaling rate maps.
     - :ref:`last-survey-images`
   * - ``RASTER_TYPE``
     - ``WeightedAvgRate_ftPerYr``
     - Averaging method for representative shoaling rates.
     - :ref:`optional-inputs`
   * - ``start_date``
     - Earliest survey
     - Start date for CSAT analysis. Surveys before this date are discarded.
     - :ref:`optional-inputs`
   * - ``VOLTHRESH``
     - −10\ :sup:`10` cy
     - Threshold volumetric change. If the loss of volume between consecutive surveys
       exceeds this magnitude, CSAT assumes the later survey is an AD survey.
     - :ref:`auto-volume-loss`

Important Note About Overwriting Output
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By default, CSAT output is stored in a directory named:

.. code-block:: none

   CSAT_distribution\output\CEXYZ_YYYYMMDD1_YYYYMMDD2\

where ``CEXYZ`` is the district symbol, ``YYYYMMDD1`` is the analysis start date, and
``YYYYMMDD2`` is the analysis end date.

.. warning::
   If CSAT is run multiple times with the same start and end dates but different input
   parameters, the most recent results will **silently overwrite** any earlier output
   with the same analysis dates. It is highly recommended to rename any earlier output
   directories with a descriptive name before rerunning CSAT — for example,
   ``CEXYZ_YYYYMMDD1_YYYYMMDD2_merge5day`` to indicate a run with a 5-day merge window.
