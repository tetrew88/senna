"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorComparisonEvent
    target = SystemMonitorTarget()
