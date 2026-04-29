Abbreviations and Mathematical Notation
========================================

Abbreviations
-------------

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Abbreviation
     - Definition
   * - AD
     - After-dredge survey
   * - BD
     - Before-dredge survey
   * - CESAS
     - Savannah District (USACE)
   * - CIRP
     - Coastal Inlets Research Program
   * - CPT
     - Channel Portfolio Tool
   * - CS
     - Condition survey
   * - CSAT
     - Corps Shoaling Analysis Tool
   * - CSV
     - Comma-separated values
   * - DIG
     - Dredging Innovations Group
   * - ERDC
     - Engineer Research and Development Center
   * - GIS
     - Geographic information system
   * - MLG
     - Mean Low Gulf
   * - MLLW
     - Mean Lower Low Water
   * - MLT
     - Mean Low Tide
   * - MLW
     - Mean Low Water
   * - MVN
     - New Orleans District (USACE)
   * - NAB
     - Baltimore District (USACE)
   * - NCF
     - National Channel Framework
   * - O&M
     - Operations and Maintenance
   * - R
     - Shoaling rate
   * - SPQ
     - Summary Planning Quantity
   * - SWG
     - Galveston District (USACE)
   * - TIN
     - Triangulated irregular network
   * - USACE
     - US Army Corps of Engineers
   * - UTM
     - Universal Transverse Mercator

Mathematical Notation
---------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Symbol
     - Definition
   * - :math:`t_j, t_k`
     - Timestamps of bathymetric surveys (:math:`j < k`), in years
   * - :math:`\Delta t_{j,k}`
     - Time elapsed between surveys :math:`t_j` and :math:`t_k` (years)
   * - :math:`z^i`
     - Elevation of the i-th survey cell relative to survey datum (ft). Positive down
       in NetCDF storage; positive up in forecast calculations.
   * - :math:`R_{i,j,k}`
     - Volumetric shoaling rate at pixel i from survey pair (j,k), in cy/yr. Positive
       = shoaling; negative = scour.
   * - :math:`\bar{R}_i`
     - Simple average shoaling rate at pixel i (cy/yr)
   * - :math:`(\bar{R}_i)_W`
     - Weighted average shoaling rate at pixel i (cy/yr)
   * - :math:`(\bar{R}_i)_{EP}`
     - Endpoint average shoaling rate at pixel i (cy/yr)
   * - :math:`(\bar{R}_i)_{W,f}`
     - Spatially filtered weighted average shoaling rate at pixel i (cy/yr)
   * - :math:`\Delta x = \Delta y`
     - Horizontal dimensions of one survey cell = **10 ft** (standard for all CSAT
       grids)
   * - :math:`N`
     - Number of bathymetric surveys in a reach
   * - :math:`M`
     - Number of valid (inter-dredge) survey pairs used in averaging
   * - :math:`\Delta V_{\%}`
     - Percent change in sediment volume between consecutive surveys
   * - :math:`\Delta V`
     - Dimensional volume change between consecutive surveys (cy)
   * - 0.27 ft/cy
     - Conversion factor from volumetric (cy/yr) to vertical (ft/yr) shoaling rate,
       assuming :math:`\Delta x = \Delta y = 10` ft
