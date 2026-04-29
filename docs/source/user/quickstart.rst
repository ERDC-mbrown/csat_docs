Quick Start Guide
=================

This section provides a checklist of steps for installing and running CSAT using the
default parameters. A description of the underlying theory and calculations is omitted
here; those are detailed in :doc:`methods`. Within this section, **action items are
shown in bold**. The remaining text is explanatory.

Downloading Python Distribution
--------------------------------

CSAT runs in a Conda environment with a specific set of Python packages. This
environment can be created using either the Anaconda or Miniconda distribution
(collectively referred to as Conda distributions).

Check for Existing Conda Distributions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Before installing Anaconda, check whether Conda is already installed:

1. Open the Start menu and search for an **Anaconda3** directory. If found, open an
   Anaconda Prompt from within that directory. If not found, skip to
   :ref:`download-anaconda`.

2. In the Anaconda Prompt, type the following command and hit Enter:

   .. code-block:: bat

      conda --version

3. If Conda is installed, a version number will be returned (e.g., ``conda 4.7.12``).
   The actual version may differ, but some version number should be listed — this means
   Anaconda is already installed. Skip to :ref:`downloading-csat`.

   If Conda is not installed, the following error will be returned:

   .. code-block:: bat

      'conda' is not recognized as an internal or external command

   On receiving this error, proceed to :ref:`download-anaconda`.

.. _download-anaconda:

Downloading and Installing Anaconda
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The following tasks should only be completed if the Anaconda3 folder was missing or if
an error was returned above. Both issues indicate that Anaconda is not preinstalled and
must be installed. The process varies depending on whether the user has a Corpsnet
computer.

On a Corpsnet Computer
^^^^^^^^^^^^^^^^^^^^^^^

These instructions are specific to USACE employees working on a Corpsnet computer,
which is defined as a computer connected to the main USACE network domain and which has
limited program installation capability. Users without a Corpsnet computer should skip
to the `On a Non-Corpsnet Computer`_ section below.

1. **Go to the USACE App Portal and search for Anaconda.** Several versions of Anaconda
   have been approved and are available for installation. Installation of the most
   recent version (version 2022.05 at the time of publication) is recommended for use
   with CSAT.

   .. note::
      At the time of publication, the software request does not require manager approval
      or additional licensing. However, installation time is variable — users have
      reported times between **10 minutes and 48 hours** following the request.

2. After receipt of Anaconda from the Enterprise Service Desk, **open a command prompt**,
   type ``conda --version``, and hit Enter. If a version number is returned, proceed to
   :ref:`downloading-csat`. If installation issues are encountered, contact the
   Enterprise Service Desk.

   .. warning::
      When trying to run ``Setup_CSAT.bat``, Corpsnet users may encounter a dialog
      indicating the script cannot run because it was downloaded from the internet. To
      correct this: right-click ``Setup_CSAT.bat`` → **Properties** → check the box
      indicating the file comes from a trusted source → reattempt.

.. _non-corpsnet:

On a Non-Corpsnet Computer
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Members of the public and USACE employees not using a Corpsnet computer may choose from
either the full Anaconda distribution or the smaller Miniconda distribution. CSAT
performance and output will be **identical** regardless of which option is selected.
Complete only **one** of the following two options:

- **Option 1 — Full Anaconda:** Visit `anaconda.com/download <https://www.anaconda.com/download>`_
  and download the installer for your operating system. Run the installer and follow the
  installation prompts.

- **Option 2 — Miniconda:** Visit
  `docs.conda.io/en/latest/miniconda.html <https://docs.conda.io/en/latest/miniconda.html>`_
  and download the installer for your operating system. Run the installer and follow the
  installation prompts.

After completing Option 1 or Option 2, open a command prompt, type
``conda --version``, and hit Enter. If a version number is returned, Anaconda is
successfully installed.

.. _downloading-csat:

Downloading CSAT
----------------

The current version of CSAT (version **2.6.4** at the time of publication) is available
on the CIRP website.

1. **Navigate to the CSAT information page** on the CIRP website:
   `https://cirp.usace.army.mil/products/csat.php <https://cirp.usace.army.mil/products/csat.php>`_

2. **Scroll to "Installation Instructions" and click the green download button.** This
   initiates the download of a ``.zip`` file containing the CSAT executable.

3. **Save the** ``.zip`` **file to an easily accessed directory.** For example, it may
   be convenient to place the CSAT download in a dedicated subdirectory of the
   Documents folder.

4. **Extract the contents of the** ``.zip`` **file** to the designated CSAT directory.
   The CSAT distribution should contain three subdirectories and four files:

   Subdirectories:

   - ``data``
   - ``output``
   - ``source code``

   Files:

   - ``csat_env310.yml``
   - ``CSAT_py_directions.docx``
   - ``Run_CSAT.bat``
   - ``Setup_CSAT.bat``

Setting Up the CSAT Environment
---------------------------------

The next step involves setting up a dedicated Conda environment containing the Python
packages required by CSAT without interfering with any packages already installed for
other applications. **Environment setup only needs to be completed once.**

1. **Double-click** ``Setup_CSAT.bat``, which should be located inside the CSAT
   distribution directory. A console window will open to show installation progress.

2. After several minutes, user input will be required. **When prompted to proceed, type**
   ``y`` **and hit Enter.** After this, environment creation will proceed without further
   input. Note that 3 to 15 minutes may elapse before the environment is fully installed.

3. **When the prompt** ``Press any key to continue`` **appears, press any key** to
   complete the installation.

4. **Verify the environment was created correctly.** Open the Start menu, enter the
   Anaconda3 folder, and open the Anaconda Prompt. Type the following command and hit
   Enter:

   .. code-block:: bat

      conda env list

   Confirm that an environment named ``csat_env310`` is present in the list.

Obtaining Input Data
--------------------

CSAT generates shoaling rate estimates from repeat surveys preprocessed into a specific
format. These preprocessed bathymetric datasets are available for download from the
CIRP website.

1. **Navigate to the CSAT input/output page** on the CIRP website:
   `https://cirp.usace.army.mil/products/csat_districts.php <https://cirp.usace.army.mil/products/csat_districts.php>`_

   Each division is accessible via its three-letter identifier using the tabs below the
   blue banner.

2. **Click the Input link next to the district of interest** to begin the data download.
   Save the zipped bathymetry file to the ``CSAT_distribution\data`` subdirectory. The
   download may take several minutes depending on file size.

3. **Extract the contents** of the zipped bathymetry to the ``CSAT_distribution\data``
   subdirectory.

4. **Verify the directory structure.** CSAT requires the following exact structure:

   .. code-block:: none

      CSAT_distribution\data\CEXYZ\

   where ``CEXYZ`` is the district symbol. If an extra directory layer is present after
   extraction, cut-and-paste the ``CEXYZ`` directory directly into the ``data``
   directory before proceeding.

For a detailed description of the data directory contents, see :doc:`inputs`.

Running CSAT
------------

CSAT is run using the batch script ``Run_CSAT.bat``, which was downloaded in
:ref:`downloading-csat`.

1. **Right-click** ``Run_CSAT.bat`` **and select Edit** to open the script in a text
   editor (e.g., Notepad or Notepad++).

   .. note::
      If security settings prevent the batch script from opening, right-click the file
      and select Rename, then change the name from ``Run_CSAT.bat`` to
      ``Run_CSAT.txt``. Double-clicking ``Run_CSAT.txt`` should now open the script in
      a text editor. After editing, rename it back to ``Run_CSAT.bat``.

2. **Update the district symbol.** The default district is Savannah District
   (``CESAS``). Replace it with the desired district symbol:

   .. code-block:: bat

      rem CHANGE DISTRICT NAME BELOW
      set DISTRICT=CEXYZ

   .. warning::
      Ensure there are **no spaces** before or after the equal sign. Extra spaces will
      cause the script to fail.

3. **(Optional) Make additional parameter changes** as described in
   :ref:`optional-inputs`. Then save the batch file.

4. **Double-click** ``Run_CSAT.bat`` **to run CSAT.** A console window will appear and
   display progress updates. No further input is required. Progress updates are
   automatically saved to ``CSAT_distribution\logging_output.log`` for debugging.

.. note::
   Total runtime depends on the number of reaches, the quantity of surveys, and the
   spatial extent of the reaches. Computing shoaling results for a single reach
   typically takes between **10 seconds and 2 minutes**.
