from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_package import check_package
from package_handbook import zip_payload


class LicenseReadbackTests(unittest.TestCase):
    def test_mismatched_license_notice_is_rejected_despite_valid_archives(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = root / "package"
            package.mkdir()
            revision = "a" * 40
            for kind in ("site", "bundle"):
                source = root / kind
                (source / "LICENSES").mkdir(parents=True)
                (source / "LICENSE.md").write_text(kind)
                for name in ("CC-BY-4.0.txt", "MIT.txt"):
                    (source / "LICENSES" / name).write_text(name)
                zip_payload(
                    source,
                    package / f"handbook-{kind}-{revision[:12]}.zip",
                    revision,
                    kind,
                )
            (package / "SHA256SUMS").write_text(
                "".join(
                    f"{sha256((package / name).read_bytes()).hexdigest()}  {name}\n"
                    for name in (
                        f"handbook-site-{revision[:12]}.zip",
                        f"handbook-bundle-{revision[:12]}.zip",
                    )
                )
            )
            with self.assertRaisesRegex(ValueError, "license file differs: LICENSE.md"):
                check_package(package, revision)


if __name__ == "__main__":
    unittest.main()
