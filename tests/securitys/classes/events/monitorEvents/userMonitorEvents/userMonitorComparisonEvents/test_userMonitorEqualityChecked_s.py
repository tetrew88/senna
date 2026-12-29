"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorEqualityChecked
    target = UserMonitorTarget()
