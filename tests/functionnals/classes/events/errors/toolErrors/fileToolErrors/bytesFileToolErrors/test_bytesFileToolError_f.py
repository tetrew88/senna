"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.bytesFileToolErrors.bytesFileToolError import *
from classes.tools.fileTools.bytesFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileToolError
    target = ToolTarget(BytesFileTool)
