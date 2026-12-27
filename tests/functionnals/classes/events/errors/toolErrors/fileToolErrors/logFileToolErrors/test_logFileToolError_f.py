"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.logFileToolError import *
from classes.tools.fileTools.logFileTools.logFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileToolError
    target = ToolTarget(LogFileTool)
