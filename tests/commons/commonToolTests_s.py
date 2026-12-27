"""extra import"""
from freezegun import freeze_time

"""core imports"""
from classes.tools.tool import *

class CommonToolTests_s:
    """
        security tests shared by the tools which manage files, folders and dates

            each test class inherit of this class and give:
                coreClass: class to test

            a test class can write again a test: its own version is then used

            test list:
                readonly_bypass_attempts
                checksum_tampering_detection
    """

    coreClass = None

    def test_security_readonly_bypass_attempts(self):
        for attrName, maliciousValue in [("toolName", "Forged"), ("toolConfig", {"safeMode": False}), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.lockedTool, attrName, maliciousValue)

        assert self.lockedTool.configure({"safeMode": False}) == False
        assert self.lockedTool.update({"toolName": "Forged", "readOnly": False}) == False
        assert self.lockedTool.readOnly == True

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = self.coreClass(id=10, toolId=55, toolConfig={"safe": True}, readOnly=False)
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        tamperedData = exported.copy()
        tamperedData["toolConfig"] = {"safe": False}
        rebuiltTool = self.coreClass(readOnly=False)
        assert rebuiltTool.from_dict(tamperedData) == True
        assert rebuiltTool.checksum != trustedChecksum
