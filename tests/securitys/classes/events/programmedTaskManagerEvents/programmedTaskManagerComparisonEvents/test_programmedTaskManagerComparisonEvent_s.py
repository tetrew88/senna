"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerComparisonEvents.programmedTaskManagerComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerComparisonEvent
    target = ProgrammedTaskManagerTarget()
