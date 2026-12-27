"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.jsonFileToolErrors.jsonFileToolError import *
from classes.tools.fileTools.jsonFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileToolError
    target = ToolTarget(JsonFileTool)
