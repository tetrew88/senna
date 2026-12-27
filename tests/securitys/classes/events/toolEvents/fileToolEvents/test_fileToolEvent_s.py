"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.fileToolEvent import *
from classes.tools.fileTools.fileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileToolEvent
    target = ToolTarget(FileTool)
