"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskComparisonEvent
    target = ProgrammedTaskTarget()
