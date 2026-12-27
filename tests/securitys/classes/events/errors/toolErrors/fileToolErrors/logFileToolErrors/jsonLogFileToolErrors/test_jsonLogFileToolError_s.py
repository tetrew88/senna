"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.jsonLogFileToolErrors.jsonLogFileToolError import *
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileToolError
    target = ToolTarget(JsonLogFileTool)
