"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskStateEvent
    target = ProgrammedTaskTarget()
