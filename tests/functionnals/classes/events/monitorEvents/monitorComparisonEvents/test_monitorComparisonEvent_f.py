"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorComparisonEvents.monitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorComparisonEvent
    target = MonitorTarget()
