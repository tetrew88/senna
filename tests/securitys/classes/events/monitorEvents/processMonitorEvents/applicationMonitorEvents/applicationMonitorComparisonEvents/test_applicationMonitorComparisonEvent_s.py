"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorComparisonEvents.applicationMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorComparisonEvent
    target = ApplicationMonitorTarget()
