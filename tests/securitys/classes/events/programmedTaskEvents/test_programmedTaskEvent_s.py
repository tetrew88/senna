"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskEvent
    target = ProgrammedTaskTarget()
