"""extra import"""
import unittest

"""core imports"""
from tests.commons.commonToolTests_f import *
from tests.commons.testHelpers.testWebs import *

class Test_webTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the WebTool

            heritage:
                CommonToolTests_f

            test scenarios (in addition to the inherited scenarios):
                1. The password is kept in a file, then a visitor gives it after a new start
                2. A visitor turns its phone, touches a button and writes in a field
    """

    coreClass = WebTool

    def setUp(self):
        self.baseData = {"id": 5, "toolId": 12, "toolConfig": {"screen": "phone"}, "readOnly": False, "tags": ["web"], "priority": 1}

    def test_scenario_password(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "password.json")
            password = WebTool.create_password()
            assert WebTool.write_private_file(path, json.dumps(WebTool.create_password_record(password)).encode(BYTES_ENCODING)) == True

            with open(path, encoding="utf-8") as passwordFile:
                record = json.load(passwordFile)

        assert WebTool.check_password(password, record) == True
        assert WebTool.check_password(WebTool.create_password(), record) == False

    def test_scenario_visitor(self):
        texts = ['{"kind": "size", "width": 780, "height": 390, "pixelRatio": 2}', '{"kind": "touch", "gesture": "press", "x": 5, "y": 6}', '{"kind": "text", "field": 1, "text": "été"}']
        messages = [WebTool.read_window_message(WebTool.read_message(text)) for text in texts]
        assert messages == [{"kind": "size", "width": 780, "height": 390, "pixelRatio": 2.0}, {"kind": "touch", "gesture": "press", "point": [5, 6]}, {"kind": "text", "field": 1, "text": "été", "revision": 0}]
