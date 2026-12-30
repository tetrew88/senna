"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerStateEvent
    target = ProgrammedTaskManagerTarget()
