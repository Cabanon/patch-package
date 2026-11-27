import site
import subprocess
import sys
import unittest
from pathlib import Path

from patch_package import main, match

test_package = "requests"
package_site = Path(site.getsitepackages()[0])
test_file = package_site / "requests" / "__version__.py"


class PatchTest(unittest.TestCase):
    def setUp(self):
        subprocess.check_call([sys.executable, "-m", "ensurepip"])

    def test_patch(self):
        subprocess.check_call([sys.executable, "-m", "pip", "install", test_package])
        with test_file.open("r") as f:
            original_lines = f.readlines()
        modified_lines = original_lines[:]
        modified_lines[5] = "MOUHAHAHA\n"
        with test_file.open("w") as f:
            f.writelines(modified_lines)
        main([test_package])
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "--force-reinstall", test_package]
        )
        self.assertEqual(test_file.read_text(), "".join(original_lines))
        main()
        print("=======")
        print(test_file.read_text())
        print("=======")
        print("".join(modified_lines))
        print("=======")
        self.assertEqual(test_file.read_text(), "".join(modified_lines))

    def test_extension_filter(self):
        subprocess.check_call([sys.executable, "-m", "pip", "install", test_package])
        lines = test_file.read_text().splitlines(True)
        lines[5] = "MOUHAHAHA\n"
        test_file.write_text("".join(lines))
        main([test_package, "-e", "js"])
        self.assertFalse(Path("patches").exists())
        main([test_package, "-e", "py"])
        self.assertTrue(any(Path("patches").glob("*.patch")))

    def test_pkg_match(self):
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "jaraco.classes"]
        )
        matches = match("jaraco")
        self.assertIn("jaraco.classes", matches)

    def test_dist_match(self):
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "jaraco.classes"]
        )
        self.assertEqual(match("classes"), ["jaraco.classes"])

    def test_fuzzy_match(self):
        self.assertEqual(match("certify"), ["certifi"])

    def tearDown(self):
        subprocess.check_call(
            [sys.executable, "-m", "pip", "uninstall", "-y", test_package]
        )
        subprocess.check_call(
            [sys.executable, "-m", "pip", "uninstall", "-y", "jaraco.classes"]
        )
        pth = Path("patches")
        if pth.exists():
            for child in pth.iterdir():
                child.unlink()
            pth.rmdir()


if __name__ == "__main__":
    unittest.main()
