"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorComparisonEvents.modMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorComparisonEvent
    target = ModMonitorTarget()
