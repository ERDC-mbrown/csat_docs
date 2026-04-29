What's New
==========

v2.6.4 (April 2025)
---------------------

Initial public documentation release accompanying ERDC/CHL SR-25-1.

- Migrated from legacy MATLAB implementation (CSAT 1.x) to open-source Python (CSAT 2.x).
- Current version documented in this user guide is **2.6.4**.
- Four shoaling rate averaging methods available: simple average, weighted average
  (default), endpoint average, and weighted average with spatial filtering.
- District-wide Summary Planning Quantity (SPQ) table output added to support
  enterprise-level O&M planning.
- GeoTIFF raster output for last survey imagery and shoaling rate maps.
- Hard-coded datum corrections for Southwest Pass (MVN) and Calcasieu Ship Channel (MVN).
- Survey merging capability for partial-coverage surveys uploaded in close temporal
  succession.

.. note::
   For the history of CSAT development prior to v2.6.4, see:

   - Dunkin, L. M., and K. N. Mitchell. 2015. *Quantitative Approach to Navigation
     Channels Asset Management.* WEDA Conference Proceedings.
   - Dunkin, L. M., L. A. Coe, and J. J. Ratcliff. 2018. *Corps Shoaling Analysis
     Tool: Predicting Channel Shoaling.* ERDC/CHL TR-18-16.
     https://dx.doi.org/10.21079/11681/30382
