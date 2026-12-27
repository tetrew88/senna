"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.bytesLogFileToolErrors.bytesLogFileToolError import *
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileToolError
    target = ToolTarget(BytesLogFileTool)
