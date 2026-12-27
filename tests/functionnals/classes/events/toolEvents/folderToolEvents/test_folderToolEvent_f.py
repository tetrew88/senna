"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.folderToolEvents.folderToolEvent import *
from classes.tools.folderTools.folderTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderToolEvent
    target = ToolTarget(FolderTool)
