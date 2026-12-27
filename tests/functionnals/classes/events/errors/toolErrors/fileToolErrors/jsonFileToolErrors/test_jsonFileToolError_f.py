"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.jsonFileToolErrors.jsonFileToolError import *
from classes.tools.fileTools.jsonFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileToolError
    target = ToolTarget(JsonFileTool)
