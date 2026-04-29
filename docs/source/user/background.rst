Background
==========

The US Army Corps of Engineers (USACE) maintains hundreds of deep-draft coastal ports
and waterways as part of its navigation mission, which is vital for sustaining maritime
commerce and national security. Recurring hydrographic surveys are a fundamental
component of navigation channel maintenance. USACE uses the hydrographic survey
processing tool **eHydro** to efficiently standardize output files across the enterprise
and provide storage of the bathymetric datasets.

The Corps Shoaling Analysis Tool (CSAT) is a **hindcast algorithm** that relies on
historical eHydro survey data to determine shoaling conditions. Based on the timing of
pre- and post-dredging surveys, CSAT determines the dates of dredging events and
calculates shoaling rates for periods undisturbed by dredging. The calculated shoaling
rates are then combined with the most recent eHydro survey elevations to **forecast the
volume of sediment exceeding various depth increments over a five-year forecasting
horizon**. These shoaling forecasts support objective decision making by USACE districts
to optimize allocation of limited dredging dollars.

Prior documentation of CSAT development begins with the conference paper by Dunkin and
Mitchell (2015), who reported on a legacy version of CSAT coded in the proprietary
MATLAB programming language. The CSAT routines were later converted to open-source
Python, and more detailed documentation of the algorithm was published by Dunkin et al.
(2018). Six additional years of software development have occurred since that report,
and there is growing interest from USACE districts to use CSAT as a practical tool for
Operations and Maintenance (O&M) planning. This user guide provides the updated
documentation required to support that usage.

CSAT's practical implementation has been illustrated by several recent studies,
including:

- Wood et al. (2017) — shoaling rates in the Matagorda Ship Channel
- Hamilton et al. (2018) — shoaling rates along the Gulf Intracoastal Waterway near Corpus Christi
- Perkey et al. (2022) — shoaling rates in the Calcasieu Ship Channel
- Hartman et al. (2022) — sediment accumulation rates along the Mississippi River's Southwest Pass
- Loney et al. (2019) — enterprise-level planning and budgeting using CSAT

Objectives
----------

There are two primary objectives of this user guide:

1. To serve as an **instruction manual** for new CSAT users who require a basic overview
   of how to download, install, and use the software.
2. To serve as an **extension of Dunkin et al. (2018)**, providing additional
   documentation of CSAT's implicit assumptions and underlying calculations.

Approach
--------

The contents of this user guide progress from simple, practical implementation to
advanced analytical methods:

- :doc:`quickstart` — Step-by-step instructions for installing and running CSAT using
  default parameters, without requiring a deeper understanding of the underlying theory.
- :doc:`inputs` — Detailed description of the CSAT input files and explanation of how
  optional input parameters can be altered for enhanced project suitability.
- :doc:`outputs` — Contents of all CSAT output files.
- :doc:`methods` — Assumptions and calculation methods on which CSAT is built, including
  optional parameters that can be modified by the user.
- :doc:`conclusions`
- :doc:`../reference/abbreviations` — Abbreviations, mathematical notation, and
  bibliography.
