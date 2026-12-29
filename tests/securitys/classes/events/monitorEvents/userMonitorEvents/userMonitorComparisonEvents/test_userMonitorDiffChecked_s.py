"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorDiffChecked
    target = UserMonitorTarget()
