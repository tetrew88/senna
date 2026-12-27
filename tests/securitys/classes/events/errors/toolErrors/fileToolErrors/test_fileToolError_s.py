"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.fileToolError import *
from classes.tools.fileTools.fileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileToolError
    target = ToolTarget(FileTool)
