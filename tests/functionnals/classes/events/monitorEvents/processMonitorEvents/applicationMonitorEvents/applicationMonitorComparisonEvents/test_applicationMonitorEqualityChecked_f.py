"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorComparisonEvents.applicationMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorEqualityChecked
    target = ApplicationMonitorTarget()
