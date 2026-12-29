"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorEqualityChecked
    target = UserMonitorTarget()
