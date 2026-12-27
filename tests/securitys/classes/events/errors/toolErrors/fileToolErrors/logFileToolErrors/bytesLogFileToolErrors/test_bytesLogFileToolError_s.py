"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.bytesLogFileToolErrors.bytesLogFileToolError import *
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileToolError
    target = ToolTarget(BytesLogFileTool)
