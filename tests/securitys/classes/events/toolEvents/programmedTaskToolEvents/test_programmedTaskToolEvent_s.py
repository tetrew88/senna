"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.programmedTaskToolEvents.programmedTaskToolEvent import *
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskToolEvent
    target = ToolTarget(ProgrammedTaskTool)
