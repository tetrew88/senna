"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.fileToolError import *
from classes.tools.fileTools.fileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileToolError
    target = ToolTarget(FileTool)
