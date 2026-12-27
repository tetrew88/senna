"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorComparisonEvents.monitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorComparisonEvent
    target = MonitorTarget()
