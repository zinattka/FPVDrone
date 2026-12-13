# Verifying and packaging FPV Drone 0.1.53

Run these commands from the repository root with Python 3.12 and Node.js 24.

```sh
python Tools/prepare_release.py --check
python Tools/prepare_release.py --output dist
```

The check compares the entire Data directory with FILE_MANIFEST.sha256, checks MCM strings and settings, and round-trips the five shipped Papyrus files through the PEX reader. It does not launch Fallout 4. The Windows controller build and the older Papyrus scenarios in CI cover only the archived 0.1.40 project.

The packaging command writes FPVDrone-0.1.53.zip and SHA256SUMS to a new directory. Paths inside the ZIP are relative to Data. The packager reopens the ZIP and checks every entry against the manifest. Only the files in Data belong in the installable package.

For a new version, review the distribution and its licenses before replacing Data. Update the version, documentation and file hashes together. Keep local settings, reports, MO2 metadata, backups and build directories out of Data. Publish the checked ZIP and SHA256SUMS from the same commit as the release tag.
