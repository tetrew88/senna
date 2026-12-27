"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolDiffChecked

            heritage:
                CommonTargetEventTests_s

            test scenarios (in addition to the inherited tests):
                toolConfig values are hidden
    """

    eventClass = ToolDiffChecked
    target = ToolTarget()

    def test_security_toolConfig_values_are_hidden(self):
        primaryTool = Tool(id=1, toolName="scanner", toolConfig={"apiKey": "oldSecret"})
        comparedTool = Tool(id=1, toolName="scanner v2", toolConfig={"apiKey": "newSecret"})

        assert self.writableInstance.compare_instances(primaryTool, comparedTool) == True
        assert self.writableInstance.isEqual == False
        assert self.writableInstance.differences["toolConfig"] == {"old": "hidden", "new": "hidden"}
        assert self.writableInstance.differences["toolName"] == {"old": "scanner", "new": "scanner v2"}

        for output in (str(self.writableInstance), self.writableInstance.to_json()):
            assert "oldSecret" not in output
            assert "newSecret" not in output

        assert primaryTool.toolConfig == {"apiKey": "oldSecret"}
        assert comparedTool.toolConfig == {"apiKey": "newSecret"}
