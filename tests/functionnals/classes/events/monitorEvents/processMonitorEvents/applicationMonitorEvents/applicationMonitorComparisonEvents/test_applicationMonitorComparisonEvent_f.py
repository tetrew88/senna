"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorComparisonEvents.applicationMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorComparisonEvent
    target = ApplicationMonitorTarget()
