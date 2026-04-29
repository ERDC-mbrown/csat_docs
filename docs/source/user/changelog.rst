Changelog
=========

This changelog records all notable changes to the Corps Shoaling Analysis Tool (CSAT).
Entries are organized by version and categorized by change type.

New entries are added automatically using `towncrier <https://towncrier.readthedocs.io>`_.
To add a changelog entry for an in-progress change, see the ``CONTRIBUTING.rst``
file in the project root for instructions on creating news fragments.

.. towncrier release notes start

v2.6.4 (April 2025)
--------------------

Initial public documentation release accompanying ERDC/CHL SR-25-1.

New Features
~~~~~~~~~~~~

- Migrated CSAT from legacy MATLAB implementation (v1.x) to open-source Python (v2.x),
  improving portability and removing the requirement for a proprietary MATLAB license.
- Added four shoaling rate averaging methods: simple average, weighted average (default),
  endpoint average, and weighted average with 7×7 median spatial filtering.
- Added district-wide Summary Planning Quantity (SPQ) table output
  (``SPQ_<district>.csv``) to support enterprise-level O&M planning.
- Added GeoTIFF raster output for last survey imagery and shoaling rate maps,
  compatible with drag-and-drop into GIS software.
- Added survey merging capability for partial-coverage surveys uploaded in close
  temporal succession (configurable via ``date_merge_window``).

Methods and Calculations
~~~~~~~~~~~~~~~~~~~~~~~~

- Hard-coded vertical datum corrections preprogrammed for Southwest Pass, Louisiana
  (MLG to MLLW, +3.5 ft, effective 26 January 2017) and Calcasieu Ship Channel,
  Louisiana (MLG to MLLW, +1.0 ft, effective 1 May 2018).
- Implemented hard-coded shoaling rate limits: upper bound of +30 ft/yr and lower
  bound of −15 ft/yr, applied automatically regardless of averaging method.
- Implemented pixelwise forward-filling of the last survey to ensure full spatial
  coverage prior to forecasting.
- Forecast uses a linear (constant-rate) shoaling model applied over a 5-year
  horizon at 6-month increments.

Data and Input/Output Changes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- CSAT input bathymetry files use NetCDF4 format. Variables include ``time``,
  ``points``, ``latitudes``, ``longitudes``, ``elevations``, ``surveyID``,
  and ``crsSTPL``.
- ``uniform_pts_table_CEXYZ.txt`` and ``reach_table_CEXYZ.txt`` added as required
  district-level input files.
- Known issue: spatially filtered weighted average (``WeightedAvgRate_MedFilt_ftPerYr``)
  may assign a shoaling rate of zero to pixels near reach corners due to zero-padding
  behavior in the Python median filter. To be addressed in a future release.

Documentation
~~~~~~~~~~~~~

- Published ERDC/CHL SR-25-1 as the official user guide for CSAT v2.6.4.
- Read the Docs site established, mirroring the structure of the CMS documentation
  at cms2d.readthedocs.io.
