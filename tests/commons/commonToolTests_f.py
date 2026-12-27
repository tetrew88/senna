"""extra import"""
from freezegun import freeze_time

"""core imports"""
from classes.tools.tool import *

class CommonToolTests_f:
    """
        functional tests shared by the tools which manage files, folders and dates

            each test class inherit of this class and give:
                coreClass: class to test

            a test class can write again a test: its own version is then used

            test list:
                checksum_integrity
                clone_and_diff_tracking
    """

    coreClass = None

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        tool = self.coreClass(**self.baseData)
        transmittedDict = tool.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedTool = self.coreClass(readOnly=False)
        assert receivedTool.from_dict(transmittedDict) == True
        assert receivedTool.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["toolVersion"] = "9.9.9"
        tamperedTool = self.coreClass(readOnly=False)
        assert tamperedTool.from_dict(tamperedDict) == True
        assert tamperedTool.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = self.coreClass(**self.baseData)
            cloneTool = original.clone(readOnly=False)

            assert isinstance(cloneTool, self.coreClass)
            assert cloneTool.uuid != original.uuid
            assert cloneTool != original

            cloneTool._uuid = original.uuid
            cloneTool._instantiationDatetime = original.instantiationDatetime
            cloneTool._lastModificationDatetime = original.lastModificationDatetime
            assert cloneTool == original
            assert original.diff(cloneTool) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneTool.toolVersion = "1.1.0"
            differences = original.diff(cloneTool)
            assert differences["toolVersion"] == {"old": "1.0.0", "new": "1.1.0"}
