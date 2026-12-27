"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.folderToolErrors.folderToolError import *
from classes.tools.folderTools.folderTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderToolError
    target = ToolTarget(FolderTool)
