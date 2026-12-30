"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskComparisonEvent
    target = ProgrammedTaskTarget()
