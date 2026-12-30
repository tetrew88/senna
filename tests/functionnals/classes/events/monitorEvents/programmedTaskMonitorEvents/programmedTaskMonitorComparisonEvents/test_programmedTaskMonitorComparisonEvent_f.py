"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorComparisonEvent
    target = ProgrammedTaskMonitorTarget()
