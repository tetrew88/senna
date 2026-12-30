"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerComparisonEvents.programmedTaskManagerComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerComparisonEvent
    target = ProgrammedTaskManagerTarget()
