"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.folderToolErrors.folderToolError import *
from classes.tools.folderTools.folderTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderToolError
    target = ToolTarget(FolderTool)
