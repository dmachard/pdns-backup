import unittest
import subprocess
import sys

class TestImport(unittest.TestCase):
    def test_import(self):
        cmd = [sys.executable, "-c", "import pdnsbackup; pdnsbackup.run();"]

        with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT) as proc:
            output = proc.communicate()[0].decode("utf-8")
            print(output)
            self.assertIn("export file - success", output)