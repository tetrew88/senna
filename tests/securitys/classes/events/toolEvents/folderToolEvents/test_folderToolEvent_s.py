"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.folderToolEvents.folderToolEvent import *
from classes.tools.folderTools.folderTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderToolEvent
    target = ToolTarget(FolderTool)
