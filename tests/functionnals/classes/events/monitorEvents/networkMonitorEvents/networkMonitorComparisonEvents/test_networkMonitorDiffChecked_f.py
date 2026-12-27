"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorComparisonEvents.networkMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorDiffChecked
    target = NetworkMonitorTarget()
