"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.bytesFileToolErrors.bytesFileToolError import *
from classes.tools.fileTools.bytesFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileToolError
    target = ToolTarget(BytesFileTool)
