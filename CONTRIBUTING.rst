Contributing to CSAT
====================

.. _contributing-changelog:

Adding a Changelog Entry
------------------------

CSAT uses `towncrier <https://towncrier.readthedocs.io>`_ to manage changelog entries.
Rather than editing ``changelog.rst`` directly (which causes merge conflicts when
multiple contributors work simultaneously), each change is documented as a small
"fragment" file that lives in the ``changelog.d/`` directory.

Fragment File Naming
~~~~~~~~~~~~~~~~~~~~~

Fragment files follow this naming convention::

   changelog.d/<issue_number>.<type>.rst

where:

- ``<issue_number>`` is the GitHub issue or pull request number associated with the
  change (e.g., ``42``).
- ``<type>`` is one of the following:

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Type
     - Use for
   * - ``feature``
     - New capabilities added to CSAT (new output files, new input parameters, new
       averaging methods, etc.)
   * - ``bugfix``
     - Corrections to existing behavior that was producing incorrect results.
   * - ``method``
     - Changes to the underlying calculations, equations, or algorithmic assumptions.
   * - ``data``
     - Changes to input file formats, output file structure, or column definitions.
   * - ``doc``
     - Documentation-only changes (typo fixes, new examples, new sections).
   * - ``removal``
     - Deprecated features that have been removed or will be removed in a future version.

Fragment File Content
~~~~~~~~~~~~~~~~~~~~~

The content of the fragment file is plain reStructuredText describing the change in
one or a few sentences, written for a user audience. For example::

   # changelog.d/47.bugfix.rst
   Fixed zero-padding artifact in the weighted average with spatial filtering method
   (``WeightedAvgRate_MedFilt_ftPerYr``) that incorrectly assigned a shoaling rate
   of zero to pixels near reach corners.

Do not include the issue number or version in the fragment — towncrier adds those
automatically.

Building the Changelog for a Release
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a new CSAT version is ready for release, run the following command from the
project root to assemble all fragments into ``docs/source/user/changelog.rst`` and
delete the individual fragment files::

   towncrier build --version 2.7.0

To preview what the changelog will look like **without** modifying any files::

   towncrier build --version 2.7.0 --draft

The ``--draft`` flag prints the assembled changelog to the terminal without touching
the changelog file or deleting any fragments. This is useful for reviewing entries
before a release.

Updating Requirements
~~~~~~~~~~~~~~~~~~~~~

To install towncrier for local development::

   pip install towncrier

towncrier is also listed in ``requirements-dev.txt`` for convenience.
