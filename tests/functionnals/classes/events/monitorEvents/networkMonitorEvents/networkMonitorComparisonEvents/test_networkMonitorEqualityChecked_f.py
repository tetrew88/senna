"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorComparisonEvents.networkMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorEqualityChecked
    target = NetworkMonitorTarget()
