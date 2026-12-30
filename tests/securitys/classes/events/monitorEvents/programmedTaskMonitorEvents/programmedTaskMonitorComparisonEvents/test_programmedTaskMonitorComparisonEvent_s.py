"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorComparisonEvent
    target = ProgrammedTaskMonitorTarget()
