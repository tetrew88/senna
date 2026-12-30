"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.programmedTaskToolEvents.programmedTaskToolEvent import *
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskToolEvent
    target = ToolTarget(ProgrammedTaskTool)
