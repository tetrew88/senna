"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.jsonLogFileToolErrors.jsonLogFileToolError import *
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileToolError
    target = ToolTarget(JsonLogFileTool)
