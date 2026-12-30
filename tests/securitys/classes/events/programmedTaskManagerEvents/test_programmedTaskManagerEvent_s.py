"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerEvent
    target = ProgrammedTaskManagerTarget()
