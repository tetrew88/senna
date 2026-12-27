"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.fileToolEvent import *
from classes.tools.fileTools.fileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileToolEvent
    target = ToolTarget(FileTool)
