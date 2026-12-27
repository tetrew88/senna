"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.logFileToolError import *
from classes.tools.fileTools.logFileTools.logFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileToolError
    target = ToolTarget(LogFileTool)
