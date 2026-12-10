# Packages the "addon" folder into an installable .nvda-addon file.
# Usage: python build.py
import os
import re
import subprocess
import sys
import zipfile

here = os.path.dirname(os.path.abspath(__file__))
source = os.path.join(here, "addon")
# Compile the translations (addon\locale\<lang>\LC_MESSAGES\nvda.po) into the nvda.mo files NVDA reads.
subprocess.run([sys.executable, os.path.join(here, "tools", "locales.py"), "compile"], check=True)
with open(os.path.join(source, "manifest.ini"), encoding="utf-8-sig") as f:
	manifest = f.read()
name = re.search(r"^name\s*=\s*(\S+)", manifest, re.M).group(1)
version = re.search(r"^version\s*=\s*(\S+)", manifest, re.M).group(1)
target = os.path.join(here, "%s-%s.nvda-addon" % (name, version))
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
	for folder, subfolders, files in os.walk(source):
		subfolders[:] = [d for d in subfolders if d != "__pycache__"]
		for fileName in files:
			path = os.path.join(folder, fileName)
			archive.write(path, os.path.relpath(path, source).replace(os.sep, "/"))
	# The licence, kept once at the top of the repository, goes into the package too.
	archive.write(os.path.join(here, "LICENSE"), "LICENSE")
print("Created", target)
