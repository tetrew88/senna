"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorComparisonEvents.applicationMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorEqualityChecked
    target = ApplicationMonitorTarget()
