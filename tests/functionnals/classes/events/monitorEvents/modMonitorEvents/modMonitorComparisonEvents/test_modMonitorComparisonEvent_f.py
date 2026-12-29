"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorComparisonEvents.modMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorComparisonEvent
    target = ModMonitorTarget()
