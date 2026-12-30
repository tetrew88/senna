"""extra import"""
import unittest

"""core imports"""
from tests.commons.commonToolTests_s import *
from tests.commons.testHelpers.testWebs import *

class Test_webTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the WebTool

            heritage:
                CommonToolTests_s

            test scenarios (in addition to the inherited scenarios):
                1. Never an exception with bad values
                2. The password is never in its record, and two records are never the same
                3. Only the user can read the private files
                4. A false size can not fill the memory
    """

    coreClass = WebTool

    def setUp(self):
        self.lockedTool = WebTool(id=1, toolConfig={"safeMode": True}, readOnly=True)

    def test_security_bad_values_never_raise(self):
        for badValue in (None, "", "bad", "\ud800" * 12, 5, True, b"ab", [], {}, [[], []], float("nan"), 10 ** 400, {1: 2}):
            for method in (WebTool.check_password_conformity, WebTool.is_house_address, WebTool.get_window_command, WebTool.create_password_record, WebTool.read_message):
                method(badValue)

            assert WebTool.check_password(badValue, badValue) == False
            assert WebTool.write_private_file(badValue, badValue) == False
            assert WebTool.create_certificate(badValue, badValue) == False
            assert WebTool.is_certificate_usable(badValue, badValue) == False
            WebTool.read_visitor_size({"width": badValue, "height": badValue, "pixelRatio": badValue})

            for kind in ("seen", "size", "touch", "text", badValue):
                WebTool.read_window_message({"kind": kind, "gesture": badValue, "x": badValue, "y": badValue, "field": badValue, "text": badValue, "width": badValue})

    def test_security_password_record(self):
        records = [WebTool.create_password_record(TESTED_PASSWORD) for number in range(2)]
        assert TESTED_PASSWORD not in str(records)
        assert records[0]["fingerprint"] != records[1]["fingerprint"]

    @unittest.skipIf(os.name == "nt", "windows does not use these permissions: the folder of the user is protected")
    def test_security_private_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "certificate.pem")

            # an old file that everybody can read
            with open(path, "w", encoding="utf-8") as oldFile:
                oldFile.write("old")

            os.chmod(path, 0o666)
            assert WebTool.create_certificate(path, WEB_LOCAL_ADDRESS) == True
            assert os.stat(path).st_mode & 0o777 == 0o600

    def test_security_size(self):
        size = WebTool.read_visitor_size({"width": 10 ** 400, "height": 10 ** 9, "pixelRatio": 1000})
        assert size == {"width": WEB_MAXIMUM_WIDTH, "height": WEB_MAXIMUM_HEIGHT, "pixelRatio": WEB_MAXIMUM_PIXEL_RATIO}
