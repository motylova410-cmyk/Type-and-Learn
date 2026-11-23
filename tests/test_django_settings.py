import subprocess
import sys
import unittest


class DjangoSettingsTests(unittest.TestCase):
    def test_secret_key_is_stable_between_processes(self):
        code = (
            "import hashlib; "
            "from typeandlearn_site.settings import SECRET_KEY; "
            "print(hashlib.sha256(SECRET_KEY.encode()).hexdigest())"
        )
        first = subprocess.check_output([sys.executable, "-c", code], text=True)
        second = subprocess.check_output([sys.executable, "-c", code], text=True)

        self.assertEqual(first, second)
